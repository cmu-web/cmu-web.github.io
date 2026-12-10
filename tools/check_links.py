"""Build the site and check its own links and #anchors offline with lychee,
using the settings in lychee.toml. Links to other sites are left to the
weekly Check Links workflow. The pages built from _data/ show what the last
run of tools/projects.py, tools/packages.py and tools/gallery.py wrote.

    python3 tools/check_links.py
"""

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def lychee():
    """Return the command that runs lychee from PATH, or from nixpkgs through Nix."""
    if shutil.which("lychee"):
        return ["lychee"]
    if shutil.which("nix"):
        return [
            "nix",
            "--extra-experimental-features",
            "nix-command flakes",
            "shell",
            "nixpkgs#lychee",
            "-c",
            "lychee",
        ]
    sys.exit(
        "check_links.py runs lychee. Install it with Homebrew (brew install lychee), "
        "Cargo (cargo install lychee) or a release binary from "
        "https://github.com/lycheeverse/lychee/releases."
    )


def main():
    command = lychee()
    with tempfile.TemporaryDirectory() as site:
        env = {**os.environ, "PAGES_REPO_NWO": "cmu-web/cmu-web.github.io"}
        subprocess.run(
            ["bundle", "exec", "jekyll", "build", "--quiet", "--destination", site],
            cwd=ROOT,
            env=env,
            check=True,
        )
        # Resolve links that start with / from the site's root
        result = subprocess.run(
            command
            + ["--config", "lychee.toml", "--offline", "--no-progress"]
            + ["--root-dir", site, f"{site}/**/*.html"],
            cwd=ROOT,
            check=False,
        )
    sys.exit(result.returncode)


if __name__ == "__main__":
    main()
