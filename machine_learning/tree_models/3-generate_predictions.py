#!/usr/bin/env python3
"""Generate predictions using a trained tree-based classifier."""


def generate_predictions(clf, X):
    """Generate predicted class labels for input samples."""
    return clf.predict(X)
