import boto3

client = boto3.client("s3")

response = client.delete_bucket(
    Bucket="my-bucket-name-qqqqq1111",
)

print("Bucket deleted, status:", response["ResponseMetadata"]["HTTPStatusCode"])
