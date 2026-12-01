#!/usr/bin/env python3
"""Display the textual structure of a trained decision tree."""

from sklearn import tree


def draw(clf, feature_names, class_names):
    """Print the decision rules of a trained decision tree."""
    tree_rules = tree.export_text(clf, feature_names=feature_names)

    for i, name in enumerate(class_names):
        tree_rules = tree_rules.replace(
            f"class: {i}",
            f"class: {name}"
        )

    print(tree_rules)
