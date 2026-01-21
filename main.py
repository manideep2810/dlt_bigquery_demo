import dlt
from pipelines.gcs_to_bigquery import ebs_payments_daily
from pipelines.gcs_to_bigquery import list_gcs_files

def main():
    project = "dlt-bigquery-demo"
    bucket = "dlt-ebs-demo-bucket"
    prefix = "input/"

    files = list_gcs_files(
        bucket=bucket,
        prefix=prefix,
        project=project
    )

    pipeline = dlt.pipeline(
        pipeline_name="finance_pipeline",
        destination="bigquery",
        dataset_name="raw_finance"
    )

    pipeline.run(
        ebs_payments_daily(
            bucket=bucket,
            files=files,
            project=project
        )
    )

if __name__ == "__main__":
    main()
