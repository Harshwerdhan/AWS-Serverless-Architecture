import boto3
import json

def lambda_handler(event, context):
    # TODO implement
    try:
        s3 = boto3.client('s3')
        all_s3_buckets = s3.list_buckets()

        bucket_name_list = [
            bucket['Name']
            for bucket in all_s3_buckets['Buckets']
        ]

        unencrypted_bucket_list = []

        # print(bucket_name_list)

        for bucket_name in bucket_name_list:
            # Get encryption 
            encryption_enabled = s3.get_bucket_encryption(Bucket=bucket_name)
            if encryption_enabled.get('ServerSideEncryptionConfiguration') == None:
                unencrypted_bucket_list.append(bucket_name)
        
        if unencrypted_bucket_list:
            print(f"==== {len(unencrypted_bucket_list)} Unenctypted Buckets")
            for unencrypted_bucket in unencrypted_bucket_list:
                print(unencrypted_bucket)
            return {
                'statusCode': 200,
                'body': json.dumps(unencrypted_bucket_list)
            }
        else:
            print("No any unencrypted bucket found")
            return {
                'statusCode': 200,
                'body': json.dumps("No any unencrypted bucket found")
            }

    except Exception as exp:
        print(f"Error : {exp}")
        return {
            'statusCode': 200,
            'body': json.dumps(exp)
        }


lambda_handler("dfd","dfd")