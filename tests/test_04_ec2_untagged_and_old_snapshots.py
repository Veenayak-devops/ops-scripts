from datetime import datetime, timedelta, timezone

import boto3
import runpy
from moto import mock_aws


def test_untagged_ec2_and_volumes(monkeypatch, capsys):
    monkeypatch.setenv("AWS_DEFAULT_REGION", "ap-south-1")
    monkeypatch.delenv("AWS_PROFILE", raising=False)

    with mock_aws():
        ec2 = boto3.client("ec2", region_name="ap-south-1")

        tagged_response = ec2.run_instances(
            ImageId="ami-0123456789abcdef0",
            InstanceType="t2.micro",
            MinCount=1,
            MaxCount=1,
            TagSpecifications=[
                {
                    "ResourceType": "instance",
                    "Tags": [
                        {"Key": "Name", "Value": "dev-server"},
                        {"Key": "Environment", "Value": "Development"},
                        {"Key": "Project", "Value": "DevOps"},
                    ],
                }
            ],
        )
        tagged_instance_id = tagged_response["Instances"][0]["InstanceId"]

        untagged_response = ec2.run_instances(
            ImageId="ami-0123456789abcdef0",
            InstanceType="t2.micro",
            MinCount=5,
            MaxCount=5,
        )
        output = runpy.run_path("boto3/04_ec2_untagged_and_old_snapshots.py")

        printed = capsys.readouterr().out
        untagged_instance_ids = {
            instance["InstanceId"] for instance in untagged_response["Instances"]
        }
        reported_untagged_ids = {
            line.split(":", 1)[1].strip()
            for line in printed.splitlines()
            if line.startswith("Untagged Instance ID:")
        }

        assert reported_untagged_ids == untagged_instance_ids
        assert tagged_instance_id not in reported_untagged_ids
        assert len(output["volumes"]) == 6
        assert output["old_snapshots"] == []
        assert "Volume ID:" in printed
        assert "Creation Date:" in printed


def test_finds_snapshots_older_than_180_days(monkeypatch):
    monkeypatch.setenv("AWS_DEFAULT_REGION", "ap-south-1")
    monkeypatch.delenv("AWS_PROFILE", raising=False)

    with mock_aws():
        output = runpy.run_path("boto3/04_ec2_untagged_and_old_snapshots.py")

    now = datetime(2026, 12, 31, tzinfo=timezone.utc)
    snapshots = [
        {
            "SnapshotId": "snap-old",
            "StartTime": now - timedelta(days=181),
        },
        {
            "SnapshotId": "snap-at-cutoff",
            "StartTime": now - timedelta(days=180),
        },
        {
            "SnapshotId": "snap-recent",
            "StartTime": now - timedelta(days=179),
        },
    ]

    old_snapshots = output["find_snapshots_older_than"](snapshots, now)

    assert [snapshot["SnapshotId"] for snapshot in old_snapshots] == ["snap-old"]
