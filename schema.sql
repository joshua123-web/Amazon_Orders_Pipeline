-- Schema that was created using the entity relationship diagram tools within postgres

BEGIN;


CREATE TABLE IF NOT EXISTS public.orders
(
    order_id integer NOT NULL,
    order_date date,
    quantity integer,
    unit_price double precision,
    discount double precision,
    tax double precision,
    shipping_cost double precision,
    total_amount double precision,
    order_status text,
    category_id integer NOT NULL,
    brand_id integer NOT NULL,
    payment_id integer NOT NULL,
    city_id integer NOT NULL,
    state_id integer NOT NULL,
    country_id integer NOT NULL,
    customer_id integer NOT NULL,
    product_id integer NOT NULL,
    PRIMARY KEY (order_id)
);

CREATE TABLE IF NOT EXISTS public.customer
(
    customer_id integer NOT NULL,
    customer text,
    PRIMARY KEY (customer_id)
);

CREATE TABLE IF NOT EXISTS public.product
(
    product_id integer NOT NULL,
    product text,
    PRIMARY KEY (product_id)
);

CREATE TABLE IF NOT EXISTS public.category
(
    category_id integer NOT NULL,
    category text,
    PRIMARY KEY (category_id)
);

CREATE TABLE IF NOT EXISTS public.brand
(
    brand_id integer NOT NULL,
    brand text,
    PRIMARY KEY (brand_id)
);

CREATE TABLE IF NOT EXISTS public.city
(
    city_id integer NOT NULL,
    city text,
    PRIMARY KEY (city_id)
);

CREATE TABLE IF NOT EXISTS public.state
(
    state_id integer NOT NULL,
    state text,
    PRIMARY KEY (state_id)
);

CREATE TABLE IF NOT EXISTS public.country
(
    country_id integer NOT NULL,
    country text,
    PRIMARY KEY (country_id)
);

CREATE TABLE IF NOT EXISTS public.payment_method
(
    payment_id integer NOT NULL,
    payment_method text,
    PRIMARY KEY (payment_id)
);

ALTER TABLE IF EXISTS public.orders
    ADD CONSTRAINT category_fk FOREIGN KEY (category_id)
    REFERENCES public.category (category_id) MATCH SIMPLE
    ON UPDATE NO ACTION
    ON DELETE NO ACTION
    NOT VALID;


ALTER TABLE IF EXISTS public.orders
    ADD CONSTRAINT brand_fk FOREIGN KEY (brand_id)
    REFERENCES public.brand (brand_id) MATCH SIMPLE
    ON UPDATE NO ACTION
    ON DELETE NO ACTION
    NOT VALID;


ALTER TABLE IF EXISTS public.orders
    ADD CONSTRAINT payment_fk FOREIGN KEY (payment_id)
    REFERENCES public.payment_method (payment_id) MATCH SIMPLE
    ON UPDATE NO ACTION
    ON DELETE NO ACTION
    NOT VALID;


ALTER TABLE IF EXISTS public.orders
    ADD CONSTRAINT city_fk FOREIGN KEY (city_id)
    REFERENCES public.city (city_id) MATCH SIMPLE
    ON UPDATE NO ACTION
    ON DELETE NO ACTION
    NOT VALID;


ALTER TABLE IF EXISTS public.orders
    ADD CONSTRAINT state_fk FOREIGN KEY (state_id)
    REFERENCES public.state (state_id) MATCH SIMPLE
    ON UPDATE NO ACTION
    ON DELETE NO ACTION
    NOT VALID;


ALTER TABLE IF EXISTS public.orders
    ADD CONSTRAINT country_fk FOREIGN KEY (country_id)
    REFERENCES public.country (country_id) MATCH SIMPLE
    ON UPDATE NO ACTION
    ON DELETE NO ACTION
    NOT VALID;


ALTER TABLE IF EXISTS public.orders
    ADD CONSTRAINT customer_fk FOREIGN KEY (customer_id)
    REFERENCES public.customer (customer_id) MATCH SIMPLE
    ON UPDATE NO ACTION
    ON DELETE NO ACTION
    NOT VALID;


ALTER TABLE IF EXISTS public.orders
    ADD CONSTRAINT product_fk FOREIGN KEY (product_id)
    REFERENCES public.product (product_id) MATCH SIMPLE
    ON UPDATE NO ACTION
    ON DELETE NO ACTION
    NOT VALID;

END;