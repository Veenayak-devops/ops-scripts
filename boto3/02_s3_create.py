import sys

import boto3

client = boto3.client("s3", region_name="ap-south-1")
response = client.create_bucket(
    Bucket=sys.argv[1],
    CreateBucketConfiguration={
        "LocationConstraint": "ap-south-1",
        "Tags": [
            {"Key": "Environment", "Value": "Development"},
            {"Key": "Project", "Value": "DevOps"},
        ],
    },
    ACL="private",
)
print("Bucket created:", response["Location"])
