"""Sphinx settings for the Mines Financial Policies example site."""

import os

project = "Mines Financial Policies (unofficial)"
author = "M.R. Siegfied"
copyright = "policy text belongs to its original publisher (mines.edu)"

extensions = ["myst_parser", "sphinx_rtd_theme"]
source_suffix = {".md": "markdown"}
exclude_patterns = ["_build"]
language = "en"

# attrs_block sets the i, ii, iii numbering on lists.
myst_enable_extensions = ["attrs_block"]

# Keep hyphens and quotation marks exactly as they are in the policy.
smartquotes = False

html_theme = "sphinx_rtd_theme"
html_title = project
html_theme_options = {
    "navigation_depth": 5,
    "collapse_navigation": False,
    "style_external_links": True,
}
html_static_path = ["_static"]
html_css_files = ["custom.css"]
templates_path = ["_templates"]
html_show_sourcelink = False

# Read the Docs supplies this address when it builds the site.
html_baseurl = os.environ.get("READTHEDOCS_CANONICAL_URL", "")
