from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

from tools.preprocessing_tool import preprocess_data

from ml.regression.model_factory import (
    create_regression_model
)

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

import numpy as np


def train_regression_model(
    df,
    target_column,
    algorithm
):

    # -----------------------------
    # STEP 1: Prepare data
    # -----------------------------

    X, y, preprocessor = preprocess_data(
        df,
        target_column
    )


    # -----------------------------
    # STEP 2: Train/Test split
    # -----------------------------

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )


    # -----------------------------
    # STEP 3: Create model
    # -----------------------------

    model = create_regression_model(
        algorithm
    )


    # -----------------------------
    # STEP 4: Build pipeline
    # -----------------------------

    pipeline = Pipeline(
        steps=[
            (
                "preprocessor",
                preprocessor
            ),
            (
                "model",
                model
            )
        ]
    )


    # -----------------------------
    # STEP 5: Train
    # -----------------------------

    pipeline.fit(
        X_train,
        y_train
    )


    # -----------------------------
    # STEP 6: Predict
    # -----------------------------

    predictions = pipeline.predict(
        X_test
    )


    # -----------------------------
    # STEP 7: Evaluate
    # -----------------------------

    mae = mean_absolute_error(
        y_test,
        predictions
    )

    rmse = np.sqrt(
        mean_squared_error(
            y_test,
            predictions
        )
    )

    r2 = r2_score(
        y_test,
        predictions
    )


    results = {

        "algorithm": algorithm,

        "mae": mae,

        "rmse": rmse,

        "r2_score": r2
    }


    return {

        "pipeline": pipeline,

        "results": results
    }