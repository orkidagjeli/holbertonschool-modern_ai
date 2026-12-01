#!/usr/bin/env python3
"""Display the textual structure of a trained decision tree."""

from sklearn.tree import export_text


def draw(clf, feature_names, class_names):
    """Print the decision rules of a trained decision tree."""
    tree_rules = export_text(clf, feature_names=feature_names)
    print(tree_rules)
