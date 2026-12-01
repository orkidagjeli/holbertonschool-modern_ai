#!/usr/bin/env python3
"""Evaluate classifier performance using a classification report."""

from sklearn import metrics


def evaluate(true_labels, predicted_labels, class_names):
    """Generate a classification report for the classifier."""
    return metrics.classification_report(
        true_labels,
        predicted_labels,
        target_names=class_names
    )
