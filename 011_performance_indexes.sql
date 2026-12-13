-- data-lineage-tracker: dataset dependency analysis
CREATE INDEX IF NOT EXISTS ix_source_batch_time ON source_records(batch_id, event_time);
CREATE INDEX IF NOT EXISTS ix_source_business_key ON source_records(business_key);
CREATE INDEX IF NOT EXISTS ix_curated_updated_at ON curated_records(updated_at);
