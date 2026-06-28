import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from pyspark.sql import SparkSession
from awsglue.job import Job

# 1. Fetch parameters dynamically (No input_file to prevent crashes)
args = getResolvedOptions(sys.argv, ['JOB_NAME', 'src_bucket', 'dst_bucket'])

sc = SparkContext.getOrCreate()
glueContext = GlueContext(sc)
logger = glueContext.get_logger()
spark = SparkSession.builder.getOrCreate()

# Initialize tracking for the Glue Workflow engine
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# Extract dynamic bucket names sent by Lambda/Workflow
SRC_BUCKET = args['src_bucket']    
DST_BUCKET = args['dst_bucket']    

# Point directly to the root of the buckets as planned
source_path = f"s3://{SRC_BUCKET}/"
destination_path = f"s3://{DST_BUCKET}/parquet-output/"

logger.info(f"Reading CSV from bucket root: {source_path}")

# 2. Your exact reading logic (scanning the entire bucket root dynamically)
df = spark.read.option("header", "true").csv(source_path)

logger.info(f"Writing Parquet to destination: {destination_path}")

# 3. Your exact writing logic + adding standard at-rest encryption
df.write.mode("overwrite") \
    .option("parquet.encryption.type", "SSE-S3") \
    .parquet(destination_path)

logger.info("Done")

# Commit updates the Glue Workflow state so the next pipeline stage triggers
job.commit()