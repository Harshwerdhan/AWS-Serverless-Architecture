# AWS-Serverless-Architecture
In this repository we work around EC2, S3, Lambda, DynmoDB, SNS, SQS, ELB using boto3 SDK

### Context
- [x] Automated Instance Management Using AWS Lambda and Boto3
- [x] Automated S3 Bucket Cleanup Using AWS Lambda and Boto3
- [x] Monitor Unencrypted S3 Buckets Using AWS Lambda and Boto3
- [x] Automatic EBS Snapshot and Cleanup Using AWS Lambda and Boto3


## Automated Instance Management Using AWS Lambda and Boto3
**Objective:** We will create a Lambda function that will automatically manage the stopping and starting of EC2 instances based on tags. (Auto-Start, Auto-Stop)

### Setup two EC2 instances with tags
- First Instance  
    ![Auto-Start-instance](screenclip/auto-start-tags.png)
- Second Instance  
    ![Auto-Stop-instance](screenclip/auto-stop-tags.png)3
### Create Lambda function, attach IAM permissions, add Code and run test 
- Create lambda function   
    ![Create Lambda function](screenclip/create-lambda-function.png)
- Assign IAM permission for EC2      
    ![IAM for EC2 Permission](screenclip/IAM-role-EC2-full-access.png)
- Add code and deploy      
    [Automate EC2 Code](scripts/automateEC2-Start-Stop.py)
- Configure timeout   
    ![Configure timeout](screenclip/configure-timeout.png)
- Create Test event with `{}`
- Test Result   
    ![Test Result](screenclip/test-result.png)
- Cloud Watch Result   
    ![Cloud Watch Result](screenclip/cloud-watch-result.png)

## Automated S3 Bucket Cleanup Using AWS Lambda and Boto3
**Objective:** Automate the deletion of files older than 30 days in a specific S3 bucket.
### Setup S3 bucket
- Create bucket   
    ![Create bucket](screenclip/create-s3-bucket.png)
- Upload files and add metadata   
    ![Upload files with metadata](screenclip/add-files-with-metadata-in-s3-bucket.png)
### Create Lambda function, attach IAM permissions, add Code and run test
- Create lambda function   
    ![Lambda function for s3 bucket cleanup](screenclip/lambda-function-for-s3-bucket-cleanup.png)
- Assign IAM permission for S3   
    ![IAM for S3 Permission](screenclip/IAM-role-S3-full-access.png)
- Add Code and deploy   
    [S3 bucket clenup code](scripts/lambda-function-for-s3-bucket-cleanup.py)
- Test Result    
    ![Test Result](screenclip/s3-clenup-test-result.png)
- Add Custom Metadata with `backdate` key and a random date before 30 days   
    ![Change Metadata](screenclip/change-metadata.png)
- After Change Metadata Test Result    
    ![Test Result](screenclip/metadata-test-result.png)
- Cloud Watch Result   
    ![Metadata Cloud Watch Result](screenclip/metadata-cloud-watch-result.png)

## Monitor Unencrypted S3 Buckets Using AWS Lambda and Boto3
**Objective:** Automate the detection of S3 buckets that don't have server-side encryption enabled.

### Setup S3 buckets
- Create buckets   
    ![Four S3 buckets created](screenclip/four-s3-buckets.png)

- For disable encryption  `s3:DeleteBucketEncryption` permission is required


### Create Lambda function, attach IAM permissions, add Code and run test
- Create lambda function   
    ![Moniter S3 Buckets](screenclip/moniter-unencrypted-S3-buckets.png)
- Assign IAM permission for S3   
    ![IAM for S3 Read Only Access ](screenclip/IAM-S3-readonly-access.png)
- Add Code and deploy  
    [Monitor Unencrypted S3 Buckets Code](scripts/monitor-unencrypted-S3-buckets.py)
- Test Result    
    ![S3 Encryption Moniter Test Result ](screenclip/moniter-encryption-test-result.png)


## Automatic EBS Snapshot and Cleanup Using AWS Lambda and Boto3
**Objective:** Automate the creation of snapshots for specified EBS volumes and clean up snapshots older than 30 days.

### EBS setup
![Setup EBS and Take volume ID](screenclip/EBS-volume-id.png)

### Create Lambda function, attach IAM permissions, add Code and run test
- Create lambda function   
    ![Lambda function for automate EBS snapshot](screenclip/automatic-EBS-snapshort-and-cleanup.png)
- Assign IAM permission for S3   
    ![IAM for EC2 full access](screenclip/IAM-EC2-full-access-EBS.png)
- Add Code and deploy    
    [Automatic EBS Snapshot and Cleanup Code](scripts/automatic-EBS-snapshot-and-cleanup.py)
- Test Result   
    ![EBS Test Result](screenclip/EBS-test-result.png)
