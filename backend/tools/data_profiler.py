import pandas as pd


def profile_dataset(file_path):

    df = pd.read_csv(file_path)

    profile = {

        "rows": int(df.shape[0]),

        "columns": int(df.shape[1]),

        "column_names": df.columns.tolist(),

        "data_types": {
            column: str(df[column].dtype)
            for column in df.columns
        },

        "missing_values": {
            column: int(df[column].isnull().sum())
            for column in df.columns
        },

        "duplicate_rows": int(
            df.duplicated().sum()
        ),

        "numerical_columns": (
            df.select_dtypes(
                include="number"
            ).columns.tolist()
        ),

        "categorical_columns": (
            df.select_dtypes(
                include=["object", "category"]
            ).columns.tolist()
        )
    }

    return profile