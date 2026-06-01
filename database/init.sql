-- Initialization script for portfolio tests.
-- Simulates the registration of shared components in a unified platform.
CREATE TABLE IF NOT EXISTS shared_components (
    id SERIAL PRIMARY KEY,
    name VARCHAR(80) UNIQUE NOT NULL,
    product_area VARCHAR(100) NOT NULL,
    compliance_status VARCHAR(40) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO shared_components (name, product_area, compliance_status)
VALUES ('ConsentBanner', 'Privacy Platform', 'Approved')
ON CONFLICT (name) DO NOTHING;
