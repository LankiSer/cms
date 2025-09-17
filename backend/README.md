
# FastAPI CMS Backend

This is a minimal scaffold for a block-based CMS (ACF-like) to power a Nuxt 4 frontend.

## Key ideas

- **Posts** are generic (pages, products, blog, etc.) via `post_types`.
- **Blocks** (ACF-like) are typed via `block_types` and instantiated as `block_instances`.
- `page_blocks` attaches blocks to posts in order and stores per-instance `props` (JSONB).
- **Meta**: generic `post_meta` (JSONB) and `seo` fields.
- **Taxonomies/terms** for categories/tags.
- **Regions & sites** for multi-region/multi-site with per-region overrides.
- **Breadcrumbs** computed from post hierarchy and taxonomy parents.

## Run (dev)

Create virtualenv, install requirements and run uvicorn:

```bash
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

## API Sketch

- `GET /api/v1/pages/{id_or_slug}` → full page payload (meta + blocks) with `site` & `region` query params
- `GET /api/v1/blocks/types` → list block types and their JSON schemas
- `GET /api/v1/breadcrumbs/{id_or_slug}` → computed breadcrumbs
