-- data-lineage-tracker: dataset dependency analysis
SELECT 'missing_business_key' AS check_name, COUNT(*) AS failures
FROM source_records WHERE business_key IS NULL OR TRIM(business_key) = ''
UNION ALL
SELECT 'missing_event_time', COUNT(*) FROM source_records WHERE event_time IS NULL;
