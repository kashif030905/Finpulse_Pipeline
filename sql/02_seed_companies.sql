INSERT INTO dim_company (ticker, company_name, sector) VALUES
('TCS.NS', 'TCS', 'IT Services'),
('INFY.NS', 'Infosys', 'IT Services'),
('HDFCBANK.NS', 'HDFC Bank', 'Banking'),
('RELIANCE.NS', 'Reliance', 'Conglomerate/Energy'),
('WIPRO.NS', 'Wipro', 'IT Services')
ON CONFLICT (ticker) DO NOTHING;