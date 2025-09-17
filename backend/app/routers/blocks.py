
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db.session import get_db
from ..models.models import BlockType

router = APIRouter()

@router.get("/types")
def list_block_types(db: Session = Depends(get_db)):
    rows = db.query(BlockType).all()
    return [{"slug": r.slug, "name": r.name, "schema": r.schema} for r in rows]
