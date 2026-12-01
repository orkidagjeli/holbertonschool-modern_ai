#!/usr/bin/env python3
"""Display the textual structure of a trained decision tree."""

from sklearn import tree


def draw(clf, feature_names, class_names):
    """Print the decision rules of a trained decision tree."""
    tree_rules = tree.export_text(clf, feature_names=feature_names)
    print(tree_rules)
