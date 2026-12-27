import boto3
from botocore.exceptions import (
    BotoCoreError,
    ClientError,
)

client = boto3.client("s3")

try:
    response = client.list_buckets()
    buckets = response["Buckets"]

    if not buckets:
        print("No buckets found.")

    else:
        for bucket in buckets:
            print(bucket["Name"], bucket["CreationDate"])

except ClientError as e:
    error_code = e.response["Error"]["Code"]
    error_message = e.response["Error"]["Message"]

    print(f"AWS Error Code: {error_code}")
    print(f"Error Message: {error_message}")

except BotoCoreError as e:
    print(f"Boto3 connection/configuration error: {e}")

else:
    print("Buckets listed successfully!")
    print(f"HTTP Status: {response['ResponseMetadata']['HTTPStatusCode']}")

finally:
    print("List bucket operation completed.")
