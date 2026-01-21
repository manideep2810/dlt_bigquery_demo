from google.cloud import storage
import pandas as pd
import dlt
from io import BytesIO

def list_gcs_files(bucket: str, prefix: str, project: str):
    client = storage.Client(project=project)
    blobs = client.list_blobs(bucket, prefix=prefix)

    return [b.name for b in blobs if not b.name.endswith("/")]

@dlt.resource(
    name="ebs_payments",
    write_disposition="append",
    primary_key="row_hash"
)
def ebs_payments_daily(bucket: str, files: list, project: str):

    client = storage.Client(project=project)
    bucket_ref = client.bucket(bucket)

    for file_name in files:
        blob = bucket_ref.blob(file_name)

        # Download file as bytes
        data = blob.download_as_bytes()

        # Read CSV from memory
        df = pd.read_csv(
            BytesIO(data),
            na_values=["\\N"]
        )

        df.columns = df.columns.str.lower()

        df["row_hash"] = (
            df.astype(str)
              .apply("|".join, axis=1)
              .apply(dlt.common.utils.digest128)
        )

        yield df

