import sys
from awsglue.utils import getResolvedOptions
from awsglue.context import GlueContext
from awsglue.job import Job
from awsglue.transforms import ApplyMapping
from pyspark.context import SparkContext

# 1. GET JOB ARGUMENTS
args = getResolvedOptions(
    sys.argv,
    ["JOB_NAME"]
)

# 2. INITIALIZE SPARK AND GLUE
sc = SparkContext.getOrCreate()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(
    args["JOB_NAME"],
    args
)

# 3. READ RAW DATA FROM GLUE DATA CATALOGsource_dyf = glueContext.create_dynamic_frame.from_catalog(
    database="telecom_analytics",
    table_name="telecom_data",
    transformation_ctx="source_dyf"
)

# 4. CHECK SOURCE ROW COUNT
source_count = source_dyf.count()

print("========================================")
print("SOURCE ROW COUNT =", source_count)
print("========================================")

# 5. APPLY DATA MAPPING
mapped_dyf = ApplyMapping.apply(
    frame=source_dyf,
    mappings=[
        (
            "subscriber_id",
            "string",
            "subscriber_id",
            "string"
        ),
        (
            "tower_id",
            "string",
            "tower_id",
            "string"
        ),
        (
            "region",
            "string",
            "region",
            "string"
        ),
        (
            "timestamp",
            "string",
            "timestamp",
            "string"
        ),
        (
            "network_type",
            "string",
            "network_type",
            "string"
        ),
        (
            "signal_strength_dbm",
            "double",
            "signal_strength_dbm",
            "double"
        ),
        (
            "latency_ms",
            "double",
            "latency_ms",
            "double"
        ),
        (
            "packet_loss_pct",
            "double",
            "packet_loss_pct",
            "double"
        ),
        (
            "data_usage_mb",
            "double",
            "data_usage_mb",
            "double"
        ),
        (
            "call_duration_sec",
            "long",
            "call_duration_sec",
            "long"
        ),
        (
            "call_dropped",
            "long",
            "call_dropped",
            "long"
        )
    ],
    transformation_ctx="mapped_dyf"
)


# 6. CHECK MAPPED ROW COUNT
mapped_count = mapped_dyf.count()
print("========================================")
print("MAPPED ROW COUNT =", mapped_count)
print("========================================")
# 7. WRITE PROCESSED DATA TO S3 AS PARQUET
glueContext.write_dynamic_frame.from_options(
    frame=mapped_dyf,
    connection_type="s3",
    connection_options={
        "path": "s3://telecom-network-analytics/processed/telecom/",
        "partitionKeys": []
    },
    format="glueparquet",
    format_options={
        "compression": "snappy"
    },
    transformation_ctx="s3_output"
)

# 8. SUCCESS MESSAGE
print("========================================")
print("SUCCESS")
print("Processed telecom data written to S3")
print("Output format: Parquet")
print("Output location:")
print("s3://telecom-network-analytics/processed/telecom/")
print("========================================")

# 9. COMMIT GLUE JOB
job.commit()

