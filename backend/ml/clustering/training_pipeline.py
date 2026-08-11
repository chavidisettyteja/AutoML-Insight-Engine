import pandas as pd

from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    silhouette_score,
    davies_bouldin_score,
    calinski_harabasz_score
)

from ml.clustering.model_factory import create_clustering_model


def train_clustering_model(
    df,
    algorithm
):

        # -----------------------------
    # STEP 1
    # Select numerical features
    # -----------------------------

    X = df.select_dtypes(
        include=["number"]
    ).copy()

    if X.shape[1] < 2:

        raise ValueError(
            "Clustering requires at least "
            "two numerical features."
        )

    # -----------------------------
    # STEP 2
    # Handle missing values
    # -----------------------------

    X = X.fillna(
        X.median()
    )

    # -----------------------------
    # STEP 3
    # Scale features
    # -----------------------------

    scaler = StandardScaler()

    X_scaled = scaler.fit_transform(X)

    # -----------------------------
    # STEP 4
    # Create model
    # -----------------------------

    model = create_clustering_model(
        algorithm
    )

    # -----------------------------
    # STEP 5
    # Train model
    # -----------------------------

    labels = model.fit_predict(
        X_scaled
    )

    # -----------------------------
    # STEP 6
    # Validate clusters
    # -----------------------------

    unique_labels = set(labels)

    # DBSCAN uses -1 for noise points
    non_noise_labels = unique_labels - {-1}

    # Need at least 2 actual clusters
    if len(non_noise_labels) < 2:

        return {
            "algorithm": algorithm,

            "silhouette_score": None,

            "davies_bouldin_score": None,

            "calinski_harabasz_score": None,

            "n_clusters": len(non_noise_labels),

            "cluster_labels": labels.tolist()
        }

    # -----------------------------
    # STEP 7
    # Remove DBSCAN noise
    # for metric calculation
    # -----------------------------

    if -1 in unique_labels:

        valid_mask = labels != -1

        X_metric = X_scaled[
            valid_mask
        ]

        labels_metric = labels[
            valid_mask
        ]

    else:

        X_metric = X_scaled

        labels_metric = labels

    # -----------------------------
    # STEP 8
    # Calculate metrics
    # -----------------------------

    silhouette = silhouette_score(
        X_metric,
        labels_metric
    )

    davies_bouldin = davies_bouldin_score(
        X_metric,
        labels_metric
    )

    calinski = calinski_harabasz_score(
        X_metric,
        labels_metric
    )

    # -----------------------------
    # STEP 9
    # Return result
    # -----------------------------

    return {

        "algorithm": algorithm,

        "silhouette_score":
            float(silhouette),

        "davies_bouldin_score":
            float(davies_bouldin),

        "calinski_harabasz_score":
            float(calinski),

        "n_clusters":
            len(non_noise_labels),

        "cluster_labels":
            labels.tolist()
    }