import boto3

client = boto3.client("s3")
response = client.create_bucket(
    Bucket="my-bucket-name-qqqqq1111",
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
