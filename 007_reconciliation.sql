-- data-lineage-tracker: dataset dependency analysis
SELECT batch_id, COUNT(*) AS source_count, COUNT(DISTINCT business_key) AS distinct_keys
FROM source_records GROUP BY batch_id ORDER BY batch_id;
