# CNC Drawing Machine: Documentation

Build guide for the project, built with [VitePress](https://vitepress.dev).

## Run locally

```bash
npm install
npm run dev
```

## Add a page

1. Create `guide/my-page.md`.
2. Add it to the sidebar in `.vitepress/config.mts`.

## Deploy to GitHub Pages

1. Push this folder to a GitHub repo (branch `main`).
2. In the repo go to **Settings → Pages** and set **Source** to **GitHub Actions**.
3. Replace `YOUR-USERNAME/YOUR-REPO` in `.vitepress/config.mts`.
4. Every push to `main` rebuilds and publishes the site.
