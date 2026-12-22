# Travel policy docs (example)

An example documentation site for a university travel policy, built with Sphinx and the Read the Docs theme. It is not an official Mines site. The policy text comes from the November 2024 PDF of Financial Policies, Chapter 5. The policy in force is in the [Mines Policy Library](https://policylibrary.mines.edu/financial-policies-chapter-5/).

## Host it on Read the Docs

1. Create a public repository on GitHub and put everything in this folder at its top level, including `.readthedocs.yaml`. Files whose names start with a dot can be hidden on your computer, so check that it made it across.
2. Sign in at [app.readthedocs.org](https://app.readthedocs.org/) with GitHub.
3. Select **Add project**, choose the repository, then **Continue** and **Next**.
4. Select **This file exists** when asked about the configuration file. The first build then starts.

The project name you choose becomes the web address, so pick one that does not look official, such as `travel-policy-example`.

After that, each push to GitHub rebuilds the site. A build stops if a link is broken or a page has an error, and the last good version stays online.

## Edit the policy

Every section is a Markdown file in `docs/`, named by its number, such as `docs/5-4-1-lodging.md`. The overview is `docs/index.md`.

- A line such as `(s5-4-1)=` above a heading is that section's link name. Leave it in place, and link to it with `[5.4.1](#s5-4-1)`.
- An `{index}` block lists everyday words for a section, such as `hotel` for Lodging. They feed the search and the A to Z index. Separate them with commas.
- `{style=lower-roman}` above a list numbers it i, ii, iii.
- "Site note" boxes and the overview summaries are not policy text.

To add a page, create the file and add its name, without `.md`, to the `toctree` list in the page above it.

The unofficial label is in `docs/_templates/layout.html`. The same file asks search engines not to list the site.

## Preview it on your computer

You need Python 3.13 or later.

```
python3 -m venv .venv
.venv/bin/pip install -r docs/requirements.txt
.venv/bin/sphinx-build -W docs docs/_build/html
```

Then open `docs/_build/html/index.html`. On Windows, use `.venv\Scripts\` in place of `.venv/bin/`.
