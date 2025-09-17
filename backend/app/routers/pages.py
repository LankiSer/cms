
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from ..db.session import get_db
from ..models.models import Post, PostType, Site, Region, PageBlock, BlockInstance, BlockType, PostMeta
from typing import Optional

router = APIRouter()

@router.get("/{id_or_slug}")
def get_page(id_or_slug: str, site: str = Query(...), region: Optional[str] = Query(None), db: Session = Depends(get_db)):
    # Resolve site
    site_obj = db.query(Site).filter(Site.slug == site).first()
    if not site_obj:
        raise HTTPException(status_code=404, detail="Site not found")

    # Resolve region (optional)
    region_obj = None
    if region:
        region_obj = db.query(Region).filter(Region.code == region, Region.site_id == site_obj.id).first()

    # Resolve page by slug or id (post_type page assumed)
    page_type = db.query(PostType).filter(PostType.slug == "page").first()
    if not page_type:
        raise HTTPException(status_code=404, detail="Post type 'page' not found")

    if id_or_slug.isdigit():
        post = db.query(Post).filter(Post.id == int(id_or_slug), Post.site_id == site_obj.id, Post.post_type_id == page_type.id).first()
    else:
        post = db.query(Post).filter(Post.slug == id_or_slug, Post.site_id == site_obj.id, Post.post_type_id == page_type.id).first()

    if not post:
        raise HTTPException(status_code=404, detail="Page not found")

    # Fetch meta
    meta_rows = db.query(PostMeta).filter(PostMeta.post_id == post.id).all()
    meta = {row.key: row.value for row in meta_rows}

    # Fetch blocks (global + per-region overrides)
    q = db.query(PageBlock, BlockInstance, BlockType)         .join(BlockInstance, PageBlock.block_instance_id == BlockInstance.id)         .join(BlockType, BlockInstance.block_type_id == BlockType.id)         .filter(PageBlock.post_id == post.id)         .order_by(PageBlock.order_index.asc())

    blocks = []
    for pb, bi, bt in q.all():
        if region_obj and pb.region_id and pb.region_id != region_obj.id:
            # skip blocks meant for a different region override
            continue
        blocks.append({
            "component": f"{bt.slug}/render",  # e.g. mainbanner-block/render
            "key": bi.key,
            "props": pb.props or {},
            "schema": bt.schema
        })

    payload = {
        "id": post.id,
        "slug": post.slug,
        "title": post.title,
        "seo": post.seo or {},
        "meta": meta,
        "blocks": blocks,
        "region": region_obj.code if region_obj else None,
        "site": site_obj.slug
    }
    return payload
