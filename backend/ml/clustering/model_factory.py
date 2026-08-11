from sklearn.cluster import KMeans
from sklearn.cluster import DBSCAN
from sklearn.cluster import AgglomerativeClustering


def create_clustering_model(algorithm):

    if algorithm == "K-Means":

        return KMeans(
            n_clusters=3,
            random_state=42,
            n_init=10
        )

    elif algorithm == "DBSCAN":

        return DBSCAN(
            eps=0.5,
            min_samples=5
        )

    elif algorithm == "Agglomerative Clustering":

        return AgglomerativeClustering(
            n_clusters=3
        )

    else:

        raise ValueError(
            f"Unsupported clustering algorithm: {algorithm}"
        )