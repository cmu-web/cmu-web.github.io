# CMU Web

The home page for the cmu-web organization, at https://cmu-web.andrew.cmu.edu/.
It's built with [Jekyll & Plaid](https://themes.andrew.cmu.edu/jekyll-and-plaid/);
`index.html` is the page.

`python3 tools/check_links.py` builds the site and checks the links between
its pages, to their images, scripts and styles, and to `#` anchors, offline
with [lychee](https://lychee.cli.rs/), using the settings in `lychee.toml`.
Run it after `bundle install`; the pages built from `_data/` show what
`tools/projects.py`, `tools/packages.py` and `tools/gallery.py` last wrote.
It uses `lychee` from your `PATH`, or runs it through Nix when `nix` is
installed; otherwise, install it with Homebrew (`brew install lychee`),
Cargo (`cargo install lychee`) or a release binary from
[lychee's releases](https://github.com/lycheeverse/lychee/releases). The
Check Copy workflow runs it on every push and pull request, and the
[Check Links workflow](.github/workflows/check-links.yml) checks links to
other sites weekly and opens an issue listing the broken ones.
