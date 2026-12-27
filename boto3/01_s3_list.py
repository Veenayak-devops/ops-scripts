import boto3

client = boto3.client("s3")
response = client.list_buckets()
buckets = response["Buckets"]
if not buckets:
    print("No buckets found.")

for bucket in buckets:
    print(bucket["Name"], bucket["CreationDate"])
