
import boto3
from datetime import datetime, timezone, timedelta

ec2 = boto3.client("ec2")

RETENTION_DAYS = 30
DRY_RUN = True

def lambda_handler(event, context):

    print("Starting EBS Snapshot Inspection")

    cutoff_date = datetime.now(timezone.utc) - timedelta(
        days=RETENTION_DAYS
    )

    paginator = ec2.get_paginator("describe_snapshots")

    total = 0
    eligible = 0

    for page in paginator.paginate(OwnerIds=["self"]):
        for snapshot in page.get("Snapshots", []):

            total += 1

            snapshot_id = snapshot["SnapshotId"]
            start_time = snapshot["StartTime"]

            tags = {
                tag["Key"]: tag["Value"]
                for tag in snapshot.get("Tags", [])
            }

            approved = tags.get("CleanupApproved", "").lower() == "true"

            if start_time < cutoff_date and approved:

                eligible += 1

                print(f"Eligible snapshot: {snapshot_id}")

                if DRY_RUN:
                    print(f"DRY RUN: Would delete {snapshot_id}")
                else:
                    ec2.delete_snapshot(
                        SnapshotId=snapshot_id
                    )
                    print(f"Deleted snapshot: {snapshot_id}")

    print(f"Total snapshots: {total}")
    print(f"Eligible snapshots: {eligible}")

    return {
        "statusCode": 200,
        "total_snapshots": total,
        "eligible_snapshots": eligible,
        "dry_run": DRY_RUN
    }
