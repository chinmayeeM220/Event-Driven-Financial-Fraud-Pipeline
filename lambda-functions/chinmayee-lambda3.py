import boto3
import json

glue_client = boto3.client('glue')

def lambda_handler(event, context):
    print(f"Received success event from Glue Job 2: {json.dumps(event)}")
    
    try:
        # Fire off gluejob-3 with parameters pointing to the secured bucket
        response = glue_client.start_job_run(
            JobName='chinmayee-gluejob-3',
            Arguments={
                '--src_bucket': 'chinmayee-secured-parquet-bucket',
                '--dst_bucket': 'chinmayee-final-confirmed-bucket',
                '--input_file': ''  # Pulls all files from the parquet_output folder
            }
        )
        
        print(f"Successfully triggered gluejob-3. Run ID: {response['JobRunId']}")
        return {
            'statusCode': 200,
            'body': json.dumps('Glue Job 3 triggered successfully.')
        }
    except Exception as e:
        print(f"Error starting Glue Job 3: {str(e)}")
        raise e