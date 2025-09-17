
INSERT INTO sites (slug, name) VALUES ('default', 'Default Site');
INSERT INTO regions (code, name, site_id) VALUES ('RU', 'Россия', 1), ('EU', 'Europe', 1);

INSERT INTO post_types (slug, name, is_hierarchical, has_archive)
VALUES ('page', 'Page', true, false), ('product', 'Product', false, true);

INSERT INTO posts (site_id, post_type_id, parent_id, slug, title, status)
VALUES (1, 1, NULL, 'home', 'Главная', 'publish');

INSERT INTO block_types (slug, name, schema) VALUES
('mainbanner-block', 'Main Banner', '{"type":"object","properties":{"headline":{"type":"string"},"subheadline":{"type":"string"},"image":{"type":"string"},"cta":{"type":"string"}},"required":["headline"]}'::jsonb);

INSERT INTO block_instances (block_type_id, key, version) VALUES (1, 'home-hero', 1);

INSERT INTO page_blocks (post_id, block_instance_id, order_index, props)
VALUES (1, 1, 1, '{"headline":"Добро пожаловать","subheadline":"Ваша новая CMS","image":"/hero.jpg","cta":"Купить"}'::jsonb);
