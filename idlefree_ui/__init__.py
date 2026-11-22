"""idlefree-ui — the IdleFree console shell, one shared copy.

The shared `<style>` block (colors and tokens, buttons, inputs, panels, tables, dialogs, the top bar, the status bar
and history) used by the IdleFree consoles (s3rds, dynamoredis, s3shift, lambdaflow, lambdazap, lambdakali). A Lambda
inlines it into its page — the project's index.html keeps a `/* idlefree-ui */` placeholder and only its own,
project-specific CSS:

    import idlefree_ui
    INDEX_HTML = INDEX_HTML.replace("/* idlefree-ui */", idlefree_ui.CSS)

Presentation only; no behavior, no dependencies.
"""
import os

__version__ = "0.1.0"

with open(os.path.join(os.path.dirname(__file__), "console.css"), encoding="utf-8") as _f:
    CSS = _f.read()   # the shell CSS, without <style> tags


def style():
    """The shell wrapped in a <style> tag."""
    return f"<style>\n{CSS}\n</style>"
