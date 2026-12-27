import runpy

import boto3
import pytest
from moto import mock_aws

SCRIPT_CREATE = "boto3/02_s3_create.py"
SCRIPT_DELETE = "boto3/03_s3_delete.py"


@pytest.fixture
def s3(monkeypatch):
    monkeypatch.setenv("AWS_DEFAULT_REGION", "ap-south-1")
    monkeypatch.delenv("AWS_PROFILE", raising=False)
    monkeypatch.setattr("sys.argv", ["script", "my-bucket-name-qqqqq1111"])
    with mock_aws():
        yield boto3.client("s3")  # the test runs here, inside fake AWS


def test_delete_bucket(s3, capsys):
    # create_result = runpy.run_path(SCRIPT_CREATE)
    # delete_result = runpy.run_path(SCRIPT_DELETE)
    runpy.run_path(SCRIPT_CREATE)
    runpy.run_path(SCRIPT_DELETE)

    output = capsys.readouterr().out  # everything the script printed
    # print("--------------------")
    # print("CREATE:", create_result["response"]["Location"])
    # print("DELETE:", delete_result["response"]["ResponseMetadata"]["HTTPStatusCode"])
    # print("--------------------")
    assert "Bucket deleted, status: 204" in output
    # assert 204 == delete_result["response"]["ResponseMetadata"]["HTTPStatusCode"]
    assert s3.list_buckets()["Buckets"] == []
