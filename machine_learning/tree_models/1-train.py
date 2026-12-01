#!/usr/bin/env python3
"""Train a tree-based classifier using Scikit-learn."""


def train_tree(clf, X, y):
    """Train the classifier using the input features and target labels."""
    clf.fit(X, y)
