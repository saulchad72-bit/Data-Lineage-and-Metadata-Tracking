-- data-lineage-tracker: dataset dependency analysis
CREATE TABLE IF NOT EXISTS curated_records (
    business_key VARCHAR(256) PRIMARY KEY,
    event_time TIMESTAMP NOT NULL,
    payload TEXT,
    batch_id VARCHAR(64) NOT NULL,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
