import sys

import boto3

client = boto3.client("s3", region_name="ap-south-1")

response = client.delete_bucket(
    Bucket=sys.argv[1],
)

print("Bucket deleted, status:", response["ResponseMetadata"]["HTTPStatusCode"])
