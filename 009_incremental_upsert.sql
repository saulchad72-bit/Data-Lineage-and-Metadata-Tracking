-- data-lineage-tracker: dataset dependency analysis
-- PostgreSQL-style upsert template; adapt MERGE syntax for the target warehouse.
INSERT INTO curated_records (business_key, event_time, payload, batch_id)
SELECT business_key, MAX(event_time), MAX(payload), MAX(batch_id)
FROM source_records GROUP BY business_key
ON CONFLICT (business_key) DO UPDATE SET
  event_time = EXCLUDED.event_time, payload = EXCLUDED.payload,
  batch_id = EXCLUDED.batch_id, updated_at = CURRENT_TIMESTAMP;
