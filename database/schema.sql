
-- PostgreSQL schema for block-based CMS (ACF-like)

CREATE TABLE sites (
  id SERIAL PRIMARY KEY,
  slug VARCHAR(64) UNIQUE NOT NULL,
  name VARCHAR(120) NOT NULL
);

CREATE TABLE regions (
  id SERIAL PRIMARY KEY,
  code VARCHAR(16) NOT NULL,
  name VARCHAR(120) NOT NULL,
  site_id INT NOT NULL REFERENCES sites(id) ON DELETE CASCADE
);
CREATE INDEX idx_regions_site ON regions(site_id);
CREATE INDEX idx_regions_code ON regions(code);

CREATE TABLE post_types (
  id SERIAL PRIMARY KEY,
  slug VARCHAR(64) UNIQUE NOT NULL,
  name VARCHAR(120) NOT NULL,
  is_hierarchical BOOLEAN DEFAULT TRUE,
  has_archive BOOLEAN DEFAULT FALSE
);

CREATE TABLE posts (
  id SERIAL PRIMARY KEY,
  site_id INT NOT NULL REFERENCES sites(id) ON DELETE CASCADE,
  post_type_id INT NOT NULL REFERENCES post_types(id),
  parent_id INT REFERENCES posts(id) ON DELETE SET NULL,
  slug VARCHAR(160) NOT NULL,
  title VARCHAR(240) NOT NULL,
  status VARCHAR(32) DEFAULT 'publish',
  region_id INT REFERENCES regions(id) ON DELETE SET NULL,
  seo JSONB,
  created_at TIMESTAMPTZ DEFAULT now(),
  updated_at TIMESTAMPTZ DEFAULT now()
);
CREATE UNIQUE INDEX uq_post_slug_in_site_type ON posts(site_id, slug, post_type_id);
CREATE INDEX idx_posts_parent ON posts(parent_id);
CREATE INDEX idx_posts_region ON posts(region_id);

CREATE TABLE post_meta (
  id SERIAL PRIMARY KEY,
  post_id INT NOT NULL REFERENCES posts(id) ON DELETE CASCADE,
  key VARCHAR(128) NOT NULL,
  value JSONB
);
CREATE INDEX idx_post_meta_key ON post_meta(key);
CREATE INDEX idx_post_meta_post ON post_meta(post_id);

CREATE TABLE taxonomies (
  id SERIAL PRIMARY KEY,
  slug VARCHAR(64) UNIQUE NOT NULL,
  name VARCHAR(120) NOT NULL,
  hierarchical BOOLEAN DEFAULT TRUE,
  post_type_id INT REFERENCES post_types(id) ON DELETE SET NULL
);

CREATE TABLE terms (
  id SERIAL PRIMARY KEY,
  taxonomy_id INT NOT NULL REFERENCES taxonomies(id) ON DELETE CASCADE,
  parent_id INT REFERENCES terms(id) ON DELETE SET NULL,
  slug VARCHAR(160) NOT NULL,
  name VARCHAR(160) NOT NULL
);
CREATE INDEX idx_terms_taxonomy ON terms(taxonomy_id);
CREATE INDEX idx_terms_parent ON terms(parent_id);

CREATE TABLE post_terms (
  id SERIAL PRIMARY KEY,
  post_id INT NOT NULL REFERENCES posts(id) ON DELETE CASCADE,
  term_id INT NOT NULL REFERENCES terms(id) ON DELETE CASCADE
);
CREATE UNIQUE INDEX uq_post_term ON post_terms(post_id, term_id);

CREATE TABLE block_types (
  id SERIAL PRIMARY KEY,
  slug VARCHAR(64) UNIQUE NOT NULL,
  name VARCHAR(120) NOT NULL,
  schema JSONB NOT NULL
);

CREATE TABLE block_instances (
  id SERIAL PRIMARY KEY,
  block_type_id INT NOT NULL REFERENCES block_types(id) ON DELETE CASCADE,
  key VARCHAR(120) NOT NULL,
  version INT DEFAULT 1
);
CREATE INDEX idx_block_instances_type ON block_instances(block_type_id);

CREATE TABLE page_blocks (
  id SERIAL PRIMARY KEY,
  post_id INT NOT NULL REFERENCES posts(id) ON DELETE CASCADE,
  block_instance_id INT NOT NULL REFERENCES block_instances(id) ON DELETE CASCADE,
  order_index INT DEFAULT 0,
  region_id INT REFERENCES regions(id) ON DELETE SET NULL,
  props JSONB
);
CREATE INDEX idx_page_blocks_post ON page_blocks(post_id);
CREATE INDEX idx_page_blocks_region ON page_blocks(region_id);
CREATE INDEX idx_page_blocks_order ON page_blocks(order_index);
