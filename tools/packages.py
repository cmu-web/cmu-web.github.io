"""List the CMU Web packages in _data/packages.json, from their repositories.

Each package describes itself; there is no list to edit by hand. Every public
repository in the cmu-web organization is searched for package files
(package.json, pyproject.toml, *.gemspec), outside tests, fixtures and
vendored code. A package is listed when its registry (npm, PyPI or RubyGems)
has it, it isn't deprecated, and the registry names that same repository as
its source, so a name someone else owns is never listed. Its sentence is the
registry's description. A repository or registry that can't be read is
skipped with a warning, so one problem never empties the list.

Run after tools/projects.py: a package's project, from _data/projects.json,
links to that project's page.

    python3 tools/packages.py

GITHUB_TOKEN, when set (as in Actions), raises GitHub's rate limit.
"""

import json
import re
import sys
import tomllib
import urllib.error
import urllib.parse
from pathlib import Path

from projects import ORG, get, sort_key

DATA = Path(__file__).resolve().parent.parent / "_data"
OUT = DATA / "packages.json"
# Registries in the order the page shows them
REGISTRIES = ["npm", "pypi", "rubygems"]
SKIP = re.compile(r"(^|/)(node_modules|vendor|tests?|fixtures?|examples?|dist|build)/")


def manifests(repo):
    """Each package file in the repository, with its registry"""
    tree = get(
        f"https://api.github.com/repos/{ORG}/{repo['name']}/git/trees/"
        f"{repo['default_branch']}?recursive=1"
    )
    for item in tree.get("tree", []):
        path = item["path"]
        if item["type"] != "blob" or SKIP.search(path):
            continue
        name = path.rsplit("/", 1)[-1]
        if name == "package.json":
            yield "npm", path
        elif name == "pyproject.toml":
            yield "pypi", path
        elif name.endswith(".gemspec"):
            yield "rubygems", path


def package_name(registry, text):
    if registry == "npm":
        manifest = json.loads(text)
        return None if manifest.get("private") else manifest.get("name")
    if registry == "pypi":
        return tomllib.loads(text).get("project", {}).get("name")
    found = re.search(r"\.name\s*=\s*[\"']([^\"']+)[\"']", text)
    return found.group(1) if found else None


def same_repo(url, repo):
    """Whether a registry's source link is this repository"""
    path = re.sub(r"^(git\+)?(https?|git|ssh)://(git@)?github\.com/", "", url or "")
    return re.sub(r"(\.git)?/*$", "", path).lower() == f"{ORG}/{repo}".lower()


def registry_entry(registry, name, repo):
    """The registry's description, page and install command, or None when the
    registry hasn't got it, it's deprecated, or its source is another repo"""
    quoted = urllib.parse.quote(name, safe="@")
    if registry == "npm":
        latest = get(f"https://registry.npmjs.org/{quoted.replace('/', '%2f')}/latest")
        source = (latest.get("repository") or {}).get("url")
        if latest.get("deprecated") or not same_repo(source, repo):
            return None
        return latest.get("description", ""), f"https://www.npmjs.com/package/{name}", f"npm install {name}"
    if registry == "pypi":
        info = get(f"https://pypi.org/pypi/{quoted}/json")["info"]
        urls = info.get("project_urls") or {}
        source = urls.get("Source") or urls.get("Repository")
        if info.get("yanked") or not same_repo(source, repo):
            return None
        return info.get("summary", ""), f"https://pypi.org/project/{name}/", f"pip install {name}"
    gem = get(f"https://rubygems.org/api/v1/gems/{quoted}.json")
    if not same_repo(gem.get("source_code_uri"), repo):
        return None
    summary = gem.get("info", "").split(". ")[0].rstrip(".") + "."
    return summary, f"https://rubygems.org/gems/{name}", f"bundle add {name}"


def main():
    projects = {p["repo"]: p for p in json.loads((DATA / "projects.json").read_text())}
    repos = get(f"https://api.github.com/orgs/{ORG}/repos?type=public&per_page=100")
    packages = []
    for repo in repos:
        if repo.get("archived") or repo.get("private"):
            continue
        try:
            found = list(manifests(repo))
        except urllib.error.HTTPError as error:
            # 409: an empty repository, with nothing to list yet
            if error.code != 409:
                print(f"warning: skipped {repo['name']}: {error}", file=sys.stderr)
            continue
        except (OSError, ValueError) as error:
            print(f"warning: skipped {repo['name']}: {error}", file=sys.stderr)
            continue
        for registry, path in found:
            try:
                text = get(
                    f"https://raw.githubusercontent.com/{ORG}/{repo['name']}/"
                    f"{repo['default_branch']}/{path}",
                    raw=True,
                )
                name = package_name(registry, text)
                entry = name and registry_entry(registry, name, repo["name"])
            except urllib.error.HTTPError as error:
                # Not published (yet): nothing to list
                if error.code != 404:
                    print(f"warning: skipped {repo['name']}/{path}: {error}", file=sys.stderr)
                continue
            except (OSError, ValueError, tomllib.TOMLDecodeError) as error:
                print(f"warning: skipped {repo['name']}/{path}: {error}", file=sys.stderr)
                continue
            if not entry:
                continue
            description, url, install = entry
            description = description.strip()
            if description and not description.endswith("."):
                description += "."
            project = projects.get(repo["name"])
            packages.append(
                {
                    "registry": registry,
                    "repo": repo["name"],
                    "name": name,
                    "description": description,
                    "url": url,
                    "install": install,
                    "project": project["name"] if project else "",
                    "project_url": project["url"] if project else "",
                }
            )
    packages.sort(
        key=lambda p: (REGISTRIES.index(p["registry"]), sort_key({"name": p["project"] or p["name"]}))
    )
    OUT.write_text(json.dumps(packages, indent=2, ensure_ascii=False) + "\n")
    print(f"_data/packages.json: {len(packages)} packages")


if __name__ == "__main__":
    main()
