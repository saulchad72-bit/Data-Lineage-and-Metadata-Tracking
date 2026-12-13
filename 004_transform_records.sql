-- data-lineage-tracker: dataset dependency analysis
SELECT record_id, business_key, event_time, TRIM(payload) AS payload_clean, batch_id
FROM source_records
WHERE business_key IS NOT NULL AND TRIM(business_key) <> '';
