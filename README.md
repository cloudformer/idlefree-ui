# idlefree-ui

**The [IdleFree](https://cloudformer.github.io/) console shell, one shared copy.** The shared CSS the IdleFree web
consoles use — colors and tokens (light / dark), buttons, inputs, panels, tables, dialogs, the top bar, the status
bar and history.

```python
import idlefree_ui

INDEX_HTML = INDEX_HTML.replace("/* idlefree-ui */", idlefree_ui.CSS)   # inline it into the page's <style>
```

Each console keeps a `/* idlefree-ui */` placeholder in its `<style>` and only its own, project-specific CSS below
it. Presentation only — no behavior, no dependencies.

## License

MIT
