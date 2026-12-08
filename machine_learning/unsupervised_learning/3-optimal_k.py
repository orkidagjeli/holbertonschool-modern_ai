#!/usr/bin/env python3
"""
Module for finding the optimal number of clusters using K-Means.
"""

from sklearn import metrics

K_Means = __import__('2-k_means').K_Means


def optimal_k(X, max_clusters, random_state):
    """Evaluates K-Means clustering using inertia and silhouette scores."""

    ks = []
    inertias = []
    silhouette_scores = []

    for k in range(2, max_clusters + 1):
        model = K_Means(
            X,
            n_clusters=k,
            random_state=random_state
        )

        labels = model.labels_

        ks.append(k)
        inertias.append(model.inertia_)

        score = metrics.silhouette_score(X, labels)
        silhouette_scores.append(score)

    return ks, inertias, silhouette_scores
