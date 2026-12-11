
import boto3

def lambda_handler(event, context):
    ec2 = boto3.client("ec2")

    print("AWS EBS Snapshot Cleanup Started")

    response = ec2.describe_snapshots(
        OwnerIds=["self"]
    )

    snapshots = response.get("Snapshots", [])

    print(f"Total snapshots found: {len(snapshots)}")

    return {
        "statusCode": 200,
        "body": "Snapshot inspection completed successfully"
    }
