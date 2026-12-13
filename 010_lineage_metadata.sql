-- data-lineage-tracker: dataset dependency analysis
CREATE TABLE IF NOT EXISTS dataset_lineage (
  upstream_dataset VARCHAR(256) NOT NULL,
  downstream_dataset VARCHAR(256) NOT NULL,
  transformation_name VARCHAR(256) NOT NULL,
  recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (upstream_dataset, downstream_dataset, transformation_name)
);
