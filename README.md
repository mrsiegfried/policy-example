# Mines Financial Policies docs (example)

An example documentation site for the Colorado School of Mines Financial Policies, built with Sphinx and the Read the Docs theme. It is not an official Mines site. The text was copied from the [Mines Policy Library](https://policylibrary.mines.edu/financial-policies/) on December 22, 2026. The policies in force are there.

## Host it on Read the Docs

1. Create a public repository on GitHub and put everything in this folder at its top level, including `.readthedocs.yaml`. Files whose names start with a dot can be hidden on your computer, so check that it made it across.
2. Sign in at [app.readthedocs.org](https://app.readthedocs.org/) with GitHub.
3. Select **Add project**, choose the repository, then **Continue** and **Next**.
4. Select **This file exists** when asked about the configuration file. The first build then starts.

The project name you choose becomes the web address, so pick one that does not look official, such as `financial-policies-example`.

After that, each push to GitHub rebuilds the site. A build stops if a link is broken or a page has an error, and the last good version stays online.

## Edit the policies

The home page is `docs/index.md`. Each chapter is a folder with one Markdown file per section, named by its number, such as `docs/chapter-2/2-9-alcohol-purchase.md`. Chapter 7 is a single file. The background section and the appendices are files directly in `docs/`.

- A line such as `(s2-9-1)=` above a heading is that section's link name. Leave it in place, and link to it with `[2.9.1](#s2-9-1)`. Whole policies use `sp`, as in `[Policy 2-9](#sp2-9)`.
- An `{index}` block lists everyday words for a section, such as `wine, beer` for alcohol. They feed the search and the A to Z index. Separate them with commas.
- `{style=lower-roman}` above a list numbers it i, ii, iii.
- "Site note" boxes and the descriptions under chapter titles are not policy text.

To add a page, create the file and add its name, without `.md`, to the `toctree` list in the chapter's `index.md`.

When Mines updates a chapter, change the text, the source line at the bottom of its pages, the version on the home page, `docs/about-the-text.md`, and the date in `docs/_templates/layout.html`.

The unofficial label is in `docs/_templates/layout.html`. The same file asks search engines not to list the site.

## Preview it on your computer

You need Python 3.13 or later.

```
python3 -m venv .venv
.venv/bin/pip install -r docs/requirements.txt
.venv/bin/sphinx-build -W docs docs/_build/html
```

Then open `docs/_build/html/index.html`. On Windows, use `.venv\Scripts\` in place of `.venv/bin/`.
