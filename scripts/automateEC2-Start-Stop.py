import boto3
import json

def lambda_handler(event, context):
    ec2 = boto3.client('ec2')

    try:
        # Find all instance taged with Auto-Start and Start instance
        start_response = ec2.describe_instances(
            Filters=[
                {
                    "Name": "tag:Action",
                    "Values":["Auto-Start","Auto-Stop"]
                }
            ]
        )

        # Get all instance Id where tag:action is Auto-Start and state is stopped
        start_instances = [
                instance['InstanceId']
                for reservation in start_response['Reservations']
                for instance in reservation['Instances']
                if instance['State']['Name'] != 'running' and next(tag['Value'] for tag in instance['Tags'] if tag['Key'] == 'Action') == "Auto-Start"
            ]



        if start_instances:
            # Start all instances
            ec2.start_instances(InstanceIds=start_instances)
            print(f"Starting instances: {start_instances}")
        else:
            print("No instances to start.")

        # Get all instance Id where tag:action is Auto-Stop and state is running
        stop_instances = [
                instance['InstanceId']
                for reservation in start_response['Reservations']
                for instance in reservation['Instances']
                if instance['State']['Name'] != 'stopped' and next(tag['Value'] for tag in instance['Tags'] if tag['Key'] == 'Action') == "Auto-Stop"
            ]


        if stop_instances:
            # Stop all instances
            ec2.stop_instances(InstanceIds=stop_instances)
            print(f"Stopping instances: {stop_instances}")
        else:
            print("No instances to stop.")
    
        result = [start_instances, stop_instances]
        print(result)

        return {
                'statusCode': 200,
                'body': json.dumps(result)
            }
    
    except Exception as exp:
        print(f"Error while starting or stopping instance : {str(exp)}")
    

# Manual Test
# lambda_handler("sdf","dsf")