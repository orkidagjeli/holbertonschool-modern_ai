#!/usr/bin/env python3
"""Standardizes a dataset using StandardScaler"""
from sklearn import preprocessing


def Standardize(X):
    """Standardizes a dataset using StandardScaler."""
    scaler = preprocessing.StandardScaler()
    return scaler.fit_transform(X)
