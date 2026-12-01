#!/usr/bin/env python3
"""Create a Random Forest Classifier."""

from sklearn import ensemble


def random_forest(n_estimators, random_state):
    """Create and return a Random Forest Classifier."""

    model = ensemble.RandomForestClassifier(
        n_estimators=n_estimators,
        random_state=random_state
    )

    return model
