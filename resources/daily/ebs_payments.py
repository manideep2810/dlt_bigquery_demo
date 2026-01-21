import dlt
import pandas as pd

@dlt.resource(
    name="ebs_payments",
    write_disposition="replace",
    primary_key="row_hash",
    columns={
        "invoice_id": {"data_type": "bigint", "nullable": False},
        "invoice_num": {"data_type": "text", "nullable": False},
        "vend_code": {"data_type": "text", "nullable": False},
        "vendor_name": {"data_type": "text", "nullable": False},
        "vendor_type_lookup_code": {"data_type": "text", "nullable": True},
        "pay_group_lookup_code": {"data_type": "text", "nullable": True},
        "ledg_name": {"data_type": "text", "nullable": False},
        "invoice_currency_code": {"data_type": "text", "nullable": False},

        # 🔥 CHANGED: decimal -> double
        "invoice_amount": {"data_type": "double", "nullable": False},
        "tot_paid": {"data_type": "double", "nullable": True},

        "inv_book_gl_dt": {"data_type": "text", "nullable": False},
        "invoice_date": {"data_type": "text", "nullable": True},
        "ebs_cr_dt": {"data_type": "text", "nullable": True},
        "source": {"data_type": "text", "nullable": True},
        "invoice_type_lookup_code": {"data_type": "text", "nullable": True},
        "description": {"data_type": "text", "nullable": True},
        "due_dt": {"data_type": "text", "nullable": True},
        "doc_sequence_value": {"data_type": "bigint", "nullable": True},
        "org_id": {"data_type": "bigint", "nullable": False},
        "set_of_books_id": {"data_type": "bigint", "nullable": False},
        "ou_name": {"data_type": "text", "nullable": True},
        "set_type": {"data_type": "text", "nullable": True},
        "check_id": {"data_type": "bigint", "nullable": True},
        "pay_gl_dt": {"data_type": "text", "nullable": True},
        "pay_alloc_dt": {"data_type": "text", "nullable": True},

        # 🔥 CHANGED
        "inv_amnt_paid": {"data_type": "double", "nullable": True},

        "check_number": {"data_type": "bigint", "nullable": False},
        "check_date": {"data_type": "text", "nullable": False},

        # 🔥 CHANGED
        "chk_amnt": {"data_type": "double", "nullable": False},

        "payment_type_flag": {"data_type": "text", "nullable": False},
        "chk_cr_dt": {"data_type": "text", "nullable": True},
        "chk_clr_gl_dt": {"data_type": "text", "nullable": True},
        "status_lookup_code": {"data_type": "text", "nullable": True},
        "bank_account_name": {"data_type": "text", "nullable": False},

    }
)
def ebs_payments_daily(files):
    for file in files:
        df = pd.read_csv(file, na_values=["\\N"])
        df.columns = df.columns.str.lower()

        df["row_hash"] = (
            df.astype(str)
              .apply("|".join, axis=1)
              .apply(dlt.common.utils.digest128)
        )

        yield df
