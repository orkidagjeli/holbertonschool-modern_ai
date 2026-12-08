#!/usr/bin/env python3
"""
Module for K-Means clustering.
"""

from sklearn import cluster


def K_Means(X, n_clusters, random_state):
    """
    Creates and fits a K-Means clustering model.

    Args:
        X: Input data (numpy.ndarray).
        n_clusters: Number of clusters.
        random_state: Random seed for reproducibility.

    Returns:
        A fitted KMeans model.
    """
    model = cluster.KMeans(
        n_clusters=n_clusters,
        random_state=random_state
    )

    model.fit(X)

    return model
