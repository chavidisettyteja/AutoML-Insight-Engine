from fastapi import FastAPI, UploadFile, File, HTTPException
import pandas as pd
from fastapi.middleware.cors import CORSMiddleware

from pipelines.automl_pipeline import run_automl_pipeline
from llm.llm_client import ask_llm

app = FastAPI(
title="AutoML Insight Engine",
description="AI-powered automated machine learning platform",
version="1.0.0"
)

app.add_middleware(
CORSMiddleware,
allow_origins=[
"http://localhost:5173",
"http://127.0.0.1:5173",
"https://automl-insight-engine.netlify.app",
],
allow_credentials=True,
allow_methods=["*"],
allow_headers=["*"],
)

@app.get("/")
def root():

    return {
        "message": "AutoML Insight Engine API",
        "status": "running"
    }

@app.post("/automl")
async def run_automl(
    file: UploadFile = File(...)
    ):

    # -----------------------------
    # STEP 1
    # Validate file
    # -----------------------------

    if not file.filename.lower().endswith(".csv"):

        raise HTTPException(
            status_code=400,
            detail="Only CSV files are supported."
        )

    # -----------------------------
    # STEP 2
    # Read CSV
    # -----------------------------

    try:

        df = pd.read_csv(file.file)

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=f"Unable to read CSV file: {str(e)}"
        )

    # -----------------------------
    # STEP 3
    # Validate dataset
    # -----------------------------

    if df.empty:

        raise HTTPException(
            status_code=400,
            detail="The uploaded dataset is empty."
        )

    if len(df.columns) < 2:

        raise HTTPException(
            status_code=400,
            detail="Dataset must contain at least two columns."
        )

    # -----------------------------
    # STEP 4
    # Dataset profiling
    # -----------------------------

    numeric_columns = (
        df.select_dtypes(
            include=["number"]
        )
        .columns
        .tolist()
    )

    categorical_columns = (
        df.select_dtypes(
            exclude=["number"]
        )
        .columns
        .tolist()
    )

    dataset_info = {

        # Dataset size
        "rows": int(df.shape[0]),

        "column_count": int(df.shape[1]),

        # ACTUAL column names
        "columns": df.columns.tolist(),

        "column_names": df.columns.tolist(),

        # Data types
        "numeric_columns": numeric_columns,

        "categorical_columns": categorical_columns,

        # Basic information
        "missing_values": {
            column: int(df[column].isna().sum())
            for column in df.columns
        },

        "unique_values": {
            column: int(df[column].nunique())
            for column in df.columns
        }
    }

    print("\n==============================")
    print("DATASET INFORMATION")
    print("==============================")
    print(dataset_info)

    # -----------------------------
    # STEP 5
    # Run AutoML
    # -----------------------------

    try:

        result = run_automl_pipeline(
            df,
            dataset_info,
            ask_llm
        )

    except Exception as e:

        print("\n==============================")
        print("AUTOML ERROR")
        print("==============================")
        print(str(e))

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    # -----------------------------
    # STEP 6
    # Return result
    # -----------------------------

    return result
