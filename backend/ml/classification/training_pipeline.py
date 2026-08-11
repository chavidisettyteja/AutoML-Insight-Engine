import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import LabelEncoder

from tools.preprocessing_tool import preprocess_data

from ml.classification.model_factory import (
    create_classification_model
)

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)


def train_classification_model(
    df,
    target_column,
    algorithm
):

    X, y, preprocessor = preprocess_data(
        df,
        target_column
    )

    label_encoder = LabelEncoder()

    y = label_encoder.fit_transform(y)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    model = create_classification_model(
        algorithm
    )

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

    pipeline.fit(
        X_train,
        y_train
    )

    predictions = pipeline.predict(
        X_test
    )

    results = {

        "algorithm": algorithm,

        "accuracy": accuracy_score(
            y_test,
            predictions
        ),

        "precision": precision_score(
            y_test,
            predictions,
            average="weighted",
            zero_division=0
        ),

        "recall": recall_score(
            y_test,
            predictions,
            average="weighted",
            zero_division=0
        ),

        "f1_score": f1_score(
            y_test,
            predictions,
            average="weighted",
            zero_division=0
        )
    }

    return {
        "pipeline": pipeline,
        "results": results
    }