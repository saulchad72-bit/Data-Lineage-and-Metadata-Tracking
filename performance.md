# Performance considerations

Start by measuring input row count, elapsed time, memory use, and output size. Prefer incremental reads, partition pruning, bounded batches, and stable business keys. Avoid collecting large Spark datasets to the driver. For skewed keys, inspect partition-size distributions before applying salting or repartitioning.
