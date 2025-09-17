
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, ForeignKey, Text, Boolean, DateTime, JSON, UniqueConstraint
from ..db.session import Base
from datetime import datetime

class Site(Base):
    __tablename__ = "sites"
    id: Mapped[int] = mapped_column(primary_key=True)
    slug: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(120))

class Region(Base):
    __tablename__ = "regions"
    id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(String(16), index=True)  # e.g. RU, KZ, EU, US-CA
    name: Mapped[str] = mapped_column(String(120))
    site_id: Mapped[int] = mapped_column(ForeignKey("sites.id"))
    site = relationship("Site", backref="regions")

class PostType(Base):
    __tablename__ = "post_types"
    id: Mapped[int] = mapped_column(primary_key=True)
    slug: Mapped[str] = mapped_column(String(64), unique=True, index=True)  # "page", "product"
    name: Mapped[str] = mapped_column(String(120))
    is_hierarchical: Mapped[bool] = mapped_column(Boolean, default=True)
    has_archive: Mapped[bool] = mapped_column(Boolean, default=False)

class Post(Base):
    __tablename__ = "posts"
    id: Mapped[int] = mapped_column(primary_key=True)
    site_id: Mapped[int] = mapped_column(ForeignKey("sites.id"))
    post_type_id: Mapped[int] = mapped_column(ForeignKey("post_types.id"))
    parent_id: Mapped[int | None] = mapped_column(ForeignKey("posts.id"), nullable=True)
    slug: Mapped[str] = mapped_column(String(160), index=True)
    title: Mapped[str] = mapped_column(String(240))
    status: Mapped[str] = mapped_column(String(32), default="publish")  # draft, publish
    region_id: Mapped[int | None] = mapped_column(ForeignKey("regions.id"), nullable=True)  # optional per-region override
    seo: Mapped[dict | None] = mapped_column(JSON, default=None)  # {"title": "...", "description": "..."}
    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (UniqueConstraint("site_id", "slug", "post_type_id", name="uq_post_slug_in_site_type"),)

class PostMeta(Base):
    __tablename__ = "post_meta"
    id: Mapped[int] = mapped_column(primary_key=True)
    post_id: Mapped[int] = mapped_column(ForeignKey("posts.id", ondelete="CASCADE"))
    key: Mapped[str] = mapped_column(String(128), index=True)
    value: Mapped[dict | None] = mapped_column(JSON, default=None)  # store as JSONB equivalent

class Taxonomy(Base):
    __tablename__ = "taxonomies"
    id: Mapped[int] = mapped_column(primary_key=True)
    slug: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(120))
    hierarchical: Mapped[bool] = mapped_column(Boolean, default=True)
    post_type_id: Mapped[int | None] = mapped_column(ForeignKey("post_types.id"), nullable=True)

class Term(Base):
    __tablename__ = "terms"
    id: Mapped[int] = mapped_column(primary_key=True)
    taxonomy_id: Mapped[int] = mapped_column(ForeignKey("taxonomies.id"))
    parent_id: Mapped[int | None] = mapped_column(ForeignKey("terms.id"), nullable=True)
    slug: Mapped[str] = mapped_column(String(160), index=True)
    name: Mapped[str] = mapped_column(String(160))

class PostTerm(Base):
    __tablename__ = "post_terms"
    id: Mapped[int] = mapped_column(primary_key=True)
    post_id: Mapped[int] = mapped_column(ForeignKey("posts.id", ondelete="CASCADE"))
    term_id: Mapped[int] = mapped_column(ForeignKey("terms.id", ondelete="CASCADE"))

class BlockType(Base):
    __tablename__ = "block_types"
    id: Mapped[int] = mapped_column(primary_key=True)
    slug: Mapped[str] = mapped_column(String(64), unique=True, index=True)  # e.g. mainbanner-block
    name: Mapped[str] = mapped_column(String(120))
    schema: Mapped[dict] = mapped_column(JSON)  # JSON schema for props

class BlockInstance(Base):
    __tablename__ = "block_instances"
    id: Mapped[int] = mapped_column(primary_key=True)
    block_type_id: Mapped[int] = mapped_column(ForeignKey("block_types.id"))
    key: Mapped[str] = mapped_column(String(120))  # reusable key/handle
    version: Mapped[int] = mapped_column(Integer, default=1)

class PageBlock(Base):
    __tablename__ = "page_blocks"
    id: Mapped[int] = mapped_column(primary_key=True)
    post_id: Mapped[int] = mapped_column(ForeignKey("posts.id", ondelete="CASCADE"))
    block_instance_id: Mapped[int] = mapped_column(ForeignKey("block_instances.id"))
    order_index: Mapped[int] = mapped_column(Integer, default=0)
    region_id: Mapped[int | None] = mapped_column(ForeignKey("regions.id"), nullable=True)  # override for region
    props: Mapped[dict | None] = mapped_column(JSON, default=None)  # instance-level props
