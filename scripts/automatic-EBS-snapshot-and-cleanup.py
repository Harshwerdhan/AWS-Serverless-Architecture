import boto3
import json
import datetime

VOLUME_ID = 'vol-06a0ca0d0a344a683'
CLENUP_PERIOD_DAYS = 30

ec2 = boto3.client('ec2')

def create_backup_snapshot(volume_id):
    try:
        # Create a snapshot
        response = ec2.create_snapshot(
            VolumeId=volume_id,
            Description=f"Automated backup for {volume_id}",
        )
        snapshot_id = response['SnapshotId']
        print(f"Created snapshot: {snapshot_id}")
        return snapshot_id
    except Exception as e:
        print(f"Error creating snapshot: {e}")
        return None


def delete_old_snapshots(volume_id, retention_days):
    try:
        # Get the current date
        current_time = datetime.datetime.now(datetime.timezone.utc)
        
        # List all snapshots for the given volume
        response = ec2.describe_snapshots(
            Filters=[
                {'Name': 'volume-id', 'Values': [volume_id]},
                {'Name': 'status', 'Values': ['completed']}
            ]
        )
        
        # Iterate through the snapshots and delete the ones older than retention period
        for snapshot in response['Snapshots']:
            snapshot_id = snapshot['SnapshotId']
            snapshot_time = snapshot['StartTime']
            age_in_days = (current_time - snapshot_time).days
            
            if age_in_days > retention_days:
                # Delete the snapshot if it exceeds the retention period
                ec2.delete_snapshot(SnapshotId=snapshot_id)
                print(f"Deleted snapshot: {snapshot_id} (Age: {age_in_days} days)")
    
    except Exception as e:
        print(f"Error cleaning up snapshots: {e}")


def lambda_handler(event, context):
    # Create a new snapshot
    new_snapshot = create_backup_snapshot(VOLUME_ID)
    
    # Cleanup old snapshots
    delete_old_snapshots(VOLUME_ID, CLENUP_PERIOD_DAYS)

    return {
        'statusCode': 200,
        'body': 'Snapshot creation and cleanup completed.'
    }

lambda_handler("str","sdd")