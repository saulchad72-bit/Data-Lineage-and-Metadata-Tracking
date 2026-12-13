-- data-lineage-tracker: dataset dependency analysis
SELECT CAST(event_time AS DATE) AS event_date, COUNT(*) AS records_processed,
       COUNT(DISTINCT business_key) AS unique_entities
FROM source_records GROUP BY CAST(event_time AS DATE) ORDER BY event_date;
