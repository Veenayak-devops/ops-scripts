import sys

import boto3
from botocore.exceptions import (
    BotoCoreError,
    ClientError,
)

if len(sys.argv) != 2:
    print("Usage: python 03_s3_delete.py <bucket-name>")
    sys.exit(1)

bucket_name = sys.argv[1]

client = boto3.client("s3", region_name="ap-south-1")

try:
    response = client.delete_bucket(
        Bucket=bucket_name,
    )

except ClientError as e:
    error_code = e.response["Error"]["Code"]
    error_message = e.response["Error"]["Message"]

    print(f"AWS Error Code: {error_code}")
    print(f"Error Message: {error_message}")

except BotoCoreError as e:
    print(f"Boto3 connection/configuration error: {e}")

else:
    print(
        "Bucket deleted, status:",
        response["ResponseMetadata"]["HTTPStatusCode"],
    )

finally:
    print("Delete bucket operation completed.")
