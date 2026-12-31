from datetime import datetime, timedelta, timezone

import boto3

client = boto3.client("ec2", region_name="ap-south-1")


def find_snapshots_older_than(snapshots, now=None):
    if now is None:
        now = datetime.now(timezone.utc)
    cutoff = now - timedelta(days=180)
    return [snapshot for snapshot in snapshots if snapshot["StartTime"] < cutoff]


response = client.describe_instances()
untagged_instances = [
    instance
    for reservation in response["Reservations"]
    for instance in reservation["Instances"]
    if not instance.get("Tags")
]

paginator = client.get_paginator("describe_volumes")
volumes = []

for page in paginator.paginate():
    volumes.extend(page["Volumes"])

snapshot_paginator = client.get_paginator("describe_snapshots")
snapshots = []
for page in snapshot_paginator.paginate(OwnerIds=["self"]):
    snapshots.extend(page["Snapshots"])
old_snapshots = find_snapshots_older_than(snapshots)

for instance in untagged_instances:
    print("Untagged Instance ID:", instance["InstanceId"])

for volume in volumes:
    print("Volume ID:", volume["VolumeId"])
    print("Size:", volume["Size"], "GiB")
    print("Volume Type:", volume["VolumeType"])
    print("State:", volume["State"])
    print("Availability Zone:", volume["AvailabilityZone"])
    print("Attachments:", volume["Attachments"])
    print("Tags:", volume.get("Tags", []))
    print("Creation Date:", volume["CreateTime"])
    print("-" * 50)

for snapshot in old_snapshots:
    print("Old EBS Snapshot ID:", snapshot["SnapshotId"])
    print("Volume ID:", snapshot["VolumeId"])
    print("Start Time:", snapshot["StartTime"])
    print("-" * 50)

if not old_snapshots:
    print("No EBS snapshots older than 180 days.")
