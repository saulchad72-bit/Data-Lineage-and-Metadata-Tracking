-- data-lineage-tracker: dataset dependency analysis
-- Replace the sample batch identifier with the orchestrator-provided batch id.
SELECT batch_id, COUNT(*) AS staged_rows, MIN(event_time) AS first_event,
       MAX(event_time) AS last_event
FROM source_records GROUP BY batch_id;
