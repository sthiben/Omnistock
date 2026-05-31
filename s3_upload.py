import os
import boto3
from config import AWS_REGION, S3_BUCKET, S3_PREFIX

LOCAL_FILE = "exports/inventario_analytics.csv"


def upload_to_s3():
    if not S3_BUCKET:
        raise ValueError("Debe configurar S3_BUCKET en el archivo .env")

    if not os.path.exists(LOCAL_FILE):
        raise FileNotFoundError("No existe el archivo de exportación. Ejecute primero: python etl_export.py")

    s3 = boto3.client("s3", region_name=AWS_REGION)

    object_key = f"{S3_PREFIX}inventario_analytics.csv"

    s3.upload_file(
        LOCAL_FILE,
        S3_BUCKET,
        object_key
    )

    print(f"Archivo cargado en s3://{S3_BUCKET}/{object_key}")


if __name__ == "__main__":
    upload_to_s3()
