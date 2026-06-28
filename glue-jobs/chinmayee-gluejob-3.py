import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from pyspark.sql import SparkSession
from awsglue.job import Job

# 1. Fetch parameters dynamically (input_file is completely removed to prevent crashes)
args = getResolvedOptions(sys.argv, ['JOB_NAME', 'src_bucket', 'dst_bucket'])

# 2. Initialize Glue and Spark contexts
sc = SparkContext.getOrCreate()
glueContext = GlueContext(sc)
logger = glueContext.get_logger()
spark = SparkSession.builder.getOrCreate()

# Initialize tracking for the Glue Workflow engine
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# Extract dynamic bucket names sent by your automated trigger
SRC_BUCKET = args['src_bucket']    
DST_BUCKET = args['dst_bucket']    

# Target your pipeline's parquet output folder cleanly from the bucket root
source_path = f"s3://{SRC_BUCKET}/parquet-output/"
destination_path = f"s3://{DST_BUCKET}/final_curated_output/"

logger.info(f"Job 3 reading Parquet files from: {source_path}")

# 3. Read the Parquet data created by Glue Job 2
df = spark.read.parquet(source_path)

logger.info("Applying curation transformations (dropping duplicates/nulls)...")

# 4. Standard Data Curation Transformations
# - drops completely identical duplicate rows
# - drops rows where essential data fields are completely missing
curated_df = df.dropDuplicates().na.drop("all")

logger.info(f"Job 3 saving final curated dataset to: {destination_path}")

# 5. Save optimized data downstream with server-side encryption enabled
curated_df.write.mode("overwrite") \
    .option("parquet.encryption.type", "SSE-S3") \
    .parquet(destination_path)

logger.info("Glue Job 3 executed and completed successfully!")

# Commit updates the Glue Workflow state so the whole pipeline finishes green
job.commit()