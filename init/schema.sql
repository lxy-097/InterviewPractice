CREATE schema instacart;

create table instacart.products (
	product_id int primary KEY,
	product_name varchar(255),
	aisle_id int,
	department_id int

);

create table instacart.orders (
	order_id int primary KEY,
	user_id int,
	eval_set varchar(255),
	order_number int,
	order_dow int,
	order_hour_of_day int,
	days_since_prior_order numeric

);

create table instacart.departments (
	department_id int primary KEY,
	department varchar(255)

);

create table instacart.aisles (
	aisle_id int primary KEY,
	aisle varchar(255)

);

SELECT current_database();
SELECT current_schema();
SET search_path TO instacart;

-- List all tables inside one schema
SELECT table_schema, table_name
FROM information_schema.tables
WHERE table_schema = 'instacart'
ORDER BY table_name;

-- SELECT column_name, data_type, is_nullable
SELECT column_name, data_type, is_nullable
FROM information_schema.columns
WHERE table_schema = 'instacart' AND table_name = 'products';

SELECT table_schema, table_name
FROM information_schema.tables
WHERE table_name ILIKE '%products%';

