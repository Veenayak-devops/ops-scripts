import sys

import boto3
from botocore.exceptions import (
    BotoCoreError,
    ClientError,
)

client = boto3.client("s3", region_name="ap-south-1")


try:
    response = client.create_bucket(
        Bucket=sys.argv[1],
        CreateBucketConfiguration={
            "LocationConstraint": "ap-south-1",
            "Tags": [
                {"Key": "Environment", "Value": "Development"},
                {"Key": "Project", "Value": "DevOps"},
            ],
        }
    )
    print("Bucket created:", response["Location"])

except ClientError as e:
    error_code = e.response["Error"]["Code"]
    error_message = e.response["Error"]["Message"]

    print(f"AWS Error Code: {error_code}")
    print(f"Error Message: {error_message}")

except BotoCoreError as e:
    print(f"Boto3 connection/configuration error: {e}")

else:
    print("Bucket created successfully!")
    print(f"HTTP Status: {response['ResponseMetadata']['HTTPStatusCode']}")

finally:
    print("Create bucket operation completed.")
