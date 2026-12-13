-- data-lineage-tracker: dataset dependency analysis
WITH ranked AS (
  SELECT *, ROW_NUMBER() OVER (PARTITION BY business_key ORDER BY event_time DESC, record_id DESC) AS rn
  FROM source_records
)
SELECT record_id, business_key, event_time, payload, batch_id
FROM ranked WHERE rn = 1;
