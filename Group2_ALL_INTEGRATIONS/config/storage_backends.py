from storages.backends.s3boto3 import S3Boto3Storage


class MinioMediaStorage(S3Boto3Storage):
    """S3-compatible storage for MinIO media files."""
    file_overwrite = False
    default_acl = None
