import runpy

import boto3
import pytest
from moto import mock_aws

SCRIPT = "boto3/01_s3_list.py"


@pytest.fixture
def s3(monkeypatch):
    monkeypatch.setenv("AWS_DEFAULT_REGION", "ap-south-1")
    monkeypatch.delenv("AWS_PROFILE", raising=False)
    with mock_aws():
        yield boto3.client("s3")  # the test runs here, inside fake AWS


def test_no_buckets(s3, capsys):
    runpy.run_path(SCRIPT)

    output = capsys.readouterr().out  # everything the script printed
    assert "No buckets found." in output


def test_prints_bucket_names(s3, capsys):
    location = {"LocationConstraint": "ap-south-1"}
    s3.create_bucket(Bucket="demo-one", CreateBucketConfiguration=location)
    s3.create_bucket(Bucket="demo-two", CreateBucketConfiguration=location)

    runpy.run_path(SCRIPT)

    output = capsys.readouterr().out
    assert "demo-one" in output
    assert "demo-two" in output
    assert "No buckets found." not in output
