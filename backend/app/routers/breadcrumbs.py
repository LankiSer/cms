
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from ..db.session import get_db
from ..models.models import Post, PostType, Site

router = APIRouter()

@router.get("/{id_or_slug}")
def breadcrumbs(id_or_slug: str, site: str = Query(...), db: Session = Depends(get_db)):
    site_obj = db.query(Site).filter(Site.slug == site).first()
    if not site_obj:
        raise HTTPException(status_code=404, detail="Site not found")

    page_type = db.query(PostType).filter(PostType.slug == "page").first()
    if not page_type:
        raise HTTPException(status_code=404, detail="Post type 'page' not found")

    if id_or_slug.isdigit():
        post = db.query(Post).filter(Post.id == int(id_or_slug), Post.site_id == site_obj.id, Post.post_type_id == page_type.id).first()
    else:
        post = db.query(Post).filter(Post.slug == id_or_slug, Post.site_id == site_obj.id, Post.post_type_id == page_type.id).first()

    if not post:
        raise HTTPException(status_code=404, detail="Page not found")

    trail = []
    cursor = post
    while cursor:
        trail.append({"id": cursor.id, "slug": cursor.slug, "title": cursor.title})
        cursor = db.query(Post).filter(Post.id == cursor.parent_id).first() if cursor.parent_id else None
    trail.reverse()
    return trail
