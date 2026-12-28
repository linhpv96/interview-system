# Technical Knowledge Hub

Static, framework-free knowledge hub built with HTML, CSS and Vanilla JavaScript ES Modules. Ready for GitHub Pages.

## Included in this first version

- Source content copied from `T_TOPICS.md`
- 6 categories, 47 topics and their concept bullets
- Dashboard and category/topic navigation
- Expandable topic mindmap tree
- Detail panel for selected topic/concept
- Client-side search across topic titles and concepts
- Dark/light theme
- Responsive layout
- GitHub Pages deployment workflow

## Run locally

Serve the folder over HTTP (do not open `index.html` using `file://` because the app fetches JSON).

```bash
python -m http.server 8000
```

Open `http://localhost:8000`.

## Update content

1. Edit `content/T_TOPICS.md`.
2. Regenerate `data/topics.json`:

```bash
python scripts/parse-topics.py
```

3. Commit and push both files.

The parser validates the current six categories and 47 topics. Update its category map/validation if the source structure changes.

## GitHub Pages deployment

1. Push this folder to a GitHub repository (the contents of this folder should be the repository root).
2. Go to **Settings → Pages**.
3. Select **GitHub Actions** as the deployment source.
4. The included workflow deploys the static files on pushes to `main`.

No Node.js, npm, bundler, framework, backend or database is required.

## Architecture

- `content/`: Markdown source of truth.
- `data/`: generated JSON consumed by browser.
- `scripts/`: optional content conversion/validation.
- `assets/js/components/`: page UI components.
- `assets/js/services/`: data access/search.
- `assets/js/mindmap/`: isolated mindmap tree adapter, renderer and events.
- `assets/css/`: design tokens, layout, components and responsive rules.

The current mindmap is a native HTML expandable tree. The renderer is intentionally isolated so it can later be replaced with Markmap or Mind Elixir.
