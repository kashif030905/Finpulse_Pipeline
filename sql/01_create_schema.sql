CREATE TABLE IF NOT EXISTS dim_company (
    company_id SERIAL PRIMARY KEY,
    ticker VARCHAR(20) UNIQUE NOT NULL,
    company_name VARCHAR(100) NOT NULL,
    sector VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS fact_prices (
    price_id SERIAL PRIMARY KEY,
    company_id INTEGER REFERENCES dim_company(company_id),
    trade_date DATE NOT NULL,
    open_price NUMERIC(12,2),
    high_price NUMERIC(12,2),
    low_price NUMERIC(12,2),
    close_price NUMERIC(12,2),
    volume BIGINT,
    UNIQUE (company_id, trade_date)
);