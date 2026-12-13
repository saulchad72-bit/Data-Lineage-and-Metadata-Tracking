-- data-lineage-tracker: dataset dependency analysis
CREATE TABLE IF NOT EXISTS source_records (
    record_id VARCHAR(128) NOT NULL,
    business_key VARCHAR(256) NOT NULL,
    event_time TIMESTAMP NOT NULL,
    payload TEXT,
    batch_id VARCHAR(64) NOT NULL,
    PRIMARY KEY (record_id, batch_id)
);
