import boto3
import json
from datetime import datetime, timedelta, timezone
from dateutil import parser

def lambda_handler(event, context):
    # TODO implement
    # Define Bucket Name, Current Datetime and Day Threshold
    # S3 bucket lastmodify date is in UTC timezone by default 

    BUCKET_NAME = "s3-bucket-used-by-lambda-function"
    CURRENT_DATE = datetime.now(timezone.utc) 
    DAY_THRESHOLD = 30



    s3 = boto3.client('s3')

    try:
        # List of all files with metadata of Bucket
        bucket_files = s3.list_objects_v2(
            Bucket= BUCKET_NAME
        )

        # Datetime threshold 
        thresold_datetime = CURRENT_DATE - timedelta(days=DAY_THRESHOLD)
        deleted_files_list = []


        if 'Contents' in bucket_files:
            for bucket_file in bucket_files['Contents']:
                file_name = bucket_file['Key']
                file_last_modified_date = bucket_file['LastModified']


                # ======== For custom Metadata key backdate ========
                # metadata_info = s3.head_object(Bucket=BUCKET_NAME, Key=file_name)
                # if metadata_info['Metadata'].get('backdate'):
                #     backdate_value = metadata_info['Metadata'].get('backdate')

                #     # Change datetime format and match timezone
                #     prased_backdate = parser.isoparse(backdate_value)
                #     if prased_backdate.tzinfo is None:
                #         prased_backdate = prased_backdate.replace(tzinfo=timezone.utc)


                #     if prased_backdate < thresold_datetime:
                #         # Delete file from bucket and store deleted file name in deleted_files_list array
                #         s3.delete_object(Bucket=BUCKET_NAME, Key=file_name)
                #         deleted_files_list.append(file_name)
                


                # ======== For last modified key ========
                if file_last_modified_date < thresold_datetime:
                    # Delete file from bucket and store deleted file name in deleted_files_list array
                    s3.delete_object(Bucket=BUCKET_NAME, Key=file_name)
                    deleted_files_list.append(file_name)

            if deleted_files_list:
                print(f"==== {len(deleted_files_list)} files deleted from {BUCKET_NAME} S3 bucket ====")
                for file in deleted_files_list:
                    print(f"- {file}")
                
                return {
                'statusCode': 200,
                'body': json.dumps(deleted_files_list)
            }
            else:
                print(f"No files older then {DAY_THRESHOLD} days to delete in {BUCKET_NAME} S3 bucket")
                return {
                    'statusCode': 200,
                    'body': json.dumps(f"No files older then {DAY_THRESHOLD} days to delete in {BUCKET_NAME} S3 bucket")
                }


        else:
            print(f"{BUCKET_NAME} Bucket is empty")
            return {
                'statusCode': 200,
                'body': json.dumps("Bucket is empty")
            }
    except Exception as exp:
        print(f"Error while deletion: {str(exp)}")


lambda_handler("sdf","sdf")
