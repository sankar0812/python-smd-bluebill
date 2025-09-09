import boto3
import os
from datetime import datetime
from config.settings import AWS_REGION, AWS_ACCESS_KEY, AWS_SECRET_KEY, S3_BUCKET, S3_KMS_KEY_ID

s3_client = boto3.client(
    "s3",
    aws_access_key_id=AWS_ACCESS_KEY,
    aws_secret_access_key=AWS_SECRET_KEY,
    region_name=AWS_REGION
)

def upload_file(file_path, client_id):
    """
    Upload file to S3 under folder structure: <YYYY-MM-DD>/<client_id>/<file.pdf>
    with KMS encryption.
    """
    today = datetime.today().strftime("%Y-%m-%d")
    filename = os.path.basename(file_path)
    key = f"{today}/{client_id}/{filename}"

    s3_client.upload_file(
        Filename=file_path,
        Bucket=S3_BUCKET,
        Key=key,
        ExtraArgs={
            'ServerSideEncryption': 'aws:kms',
            'SSEKMSKeyId': S3_KMS_KEY_ID
        }
    )
    print(f"Uploaded {file_path} to s3://{S3_BUCKET}/{key} with KMS encryption")
