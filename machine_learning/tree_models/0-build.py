#!/usr/bin/env python3
"""Build a Decision Tree Classifier."""

from sklearn import tree


def build_decision_tree(min_samples_leaf, min_samples_split, random_state):
    """Create and return a Decision Tree Classifier."""

    model = tree.DecisionTreeClassifier(
        criterion='gini',
        max_depth=None,
        min_samples_leaf=min_samples_leaf,
        min_samples_split=min_samples_split,
        random_state=random_state
    )

    return model
