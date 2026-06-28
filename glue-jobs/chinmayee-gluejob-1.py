import sys
import boto3
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.utils import getResolvedOptions


sc = SparkContext()

args = getResolvedOptions(sys.argv,['JOB_NAME','src_bucket','dst_bucket','input_file'])

input_file=args["input_file"]


# create glue context
glueContext = GlueContext(sc)
# set custom logging on
logger = glueContext.get_logger()

# Create S3 client
s3 = boto3.client('s3')

# Set the source and destination bucket names
src_bucket = args['src_bucket']
dst_bucket = args['dst_bucket']

key = input_file
logger.info("Input File -------------->")
logger.info(str(key))
copy_source = {'Bucket': src_bucket, 'Key': key}
s3.copy_object(Bucket=dst_bucket, CopySource=copy_source, Key=key)

logger.info("File copied to the destination bucket : ")

