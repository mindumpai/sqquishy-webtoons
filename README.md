# Sqquishy Webtoons

Static webtoon library: Nano Tech in Sqquishy Town (Ep1-10), The Night Ledger (Ep1-12), The Sun Also Rises, Pride and Prejudice.

Assets are stored as base64 text (`assets/**/*.webp.b64`) so they can be pushed through the GitHub connector. The Cloudflare Pages build decodes them:

- Build command: `python3 tools/decode_assets.py`
- Build output directory: `dist`
- Production branch: `main`
- Site: https://sqquishy-webtoons.pages.dev

Hash routes: `#nano`, `#night/ep01`, etc.
