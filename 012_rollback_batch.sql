-- data-lineage-tracker: dataset dependency analysis
-- Review affected rows before running a rollback in a non-demo environment.
SELECT COUNT(*) AS rows_to_review FROM source_records WHERE batch_id = 'replace-with-batch-id';
-- DELETE FROM source_records WHERE batch_id = 'replace-with-batch-id';
