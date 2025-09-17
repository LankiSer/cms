
# Nuxt 4 CMS Frontend

Nuxt 4 scaffold that renders pages using block components fetched from the FastAPI backend.

## Run (dev)

```bash
pnpm i || npm i
cp .env.example .env
pnpm dev
```

## Key pieces

- Dynamic route `pages/[...slug].vue` fetches `GET /api/v1/pages/{slug}?site=...&region=...`
- Block registry maps `component` (e.g., `mainbanner-block/render`) to actual Vue components
- Breadcrumbs loaded from `/api/v1/breadcrumbs/{slug}?site=...`
