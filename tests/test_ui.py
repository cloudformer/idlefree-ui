"""idlefree-ui: the shell CSS is present and carries its tokens and key components."""
import idlefree_ui


def test_css_has_tokens_and_components():
    css = idlefree_ui.CSS
    assert "--accent" in css and "--bg" in css and "prefers-color-scheme: dark" in css
    for cls in (".btn", ".panel", "dialog", ".status", "table"):
        assert cls in css


def test_style_wraps_in_a_tag():
    assert idlefree_ui.style().startswith("<style>") and idlefree_ui.style().rstrip().endswith("</style>")
