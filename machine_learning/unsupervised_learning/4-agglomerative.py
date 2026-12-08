#!/usr/bin/env python3
"""
Module for Agglomerative Hierarchical Clustering.
"""

from sklearn import cluster
from sklearn import metrics

Apply_PCA = __import__('1-pca').Apply_PCA


def Agglomerative_Clustering(X, n_clusters, random_state,
                             n_components, use_pca_data=True):
    """
    Performs Agglomerative Hierarchical Clustering.

    Args:
        X: Input data (numpy.ndarray).
        n_clusters: Number of clusters.
        random_state: Random seed for reproducibility.
        n_components: Number of PCA components.
        use_pca_data: Whether to apply PCA before clustering.

    Returns:
        The fitted clustering model, the data used for fitting,
        and the silhouette score (or None if n_clusters is 1).
    """
    if use_pca_data:
        X_used, _ = Apply_PCA(
            X, n_components=n_components, random_state=random_state
        )
    else:
        X_used = X

    model = cluster.AgglomerativeClustering(
        n_clusters=n_clusters,
        linkage='ward'
    )

    labels = model.fit_predict(X_used)

    if n_clusters > 1:
        score = metrics.silhouette_score(X_used, labels)
    else:
        score = None

    return model, X_used, score
