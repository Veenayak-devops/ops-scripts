import runpy

import boto3
from moto import mock_aws


def test_create_bucket(monkeypatch):
    monkeypatch.setenv("AWS_DEFAULT_REGION", "ap-south-1")
    monkeypatch.delenv("AWS_PROFILE", raising=False)
    monkeypatch.setattr("sys.argv", ["script", "my-bucket-name-qqqqq1111"])

    with mock_aws():
        # 1. Run your real script inside fake AWS
        runpy.run_path("boto3/02_s3_create.py")

        # 2. Ask fake AWS which buckets exist
        s3 = boto3.client("s3")
        names = [b["Name"] for b in s3.list_buckets()["Buckets"]]

        # 3. Check that the bucket is there
        assert "my-bucket-name-qqqqq1111" in names


def test_create_bucket_fail(monkeypatch):
    monkeypatch.setenv("AWS_DEFAULT_REGION", "ap-south-1")
    monkeypatch.delenv("AWS_PROFILE", raising=False)
    monkeypatch.setattr("sys.argv", ["script", "my-bucket-name-qqqqq1111"])

    with mock_aws():
        # 1. Run your real script inside fake AWS
        runpy.run_path("boto3/02_s3_create.py")

        # 2. Ask fake AWS which buckets exist
        s3 = boto3.client("s3")
        names = [b["Name"] for b in s3.list_buckets()["Buckets"]]

        # 3. Check that the bucket is there
        assert "my-bucket-name-qqqqq1112" not in names
