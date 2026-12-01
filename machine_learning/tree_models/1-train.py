#!/usr/bin/env python3

def train_tree(clf, X, y):
    """
    Trains a tree-based classifier.
    """
    clf.fit(X, y)
