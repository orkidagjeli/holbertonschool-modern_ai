#!/usr/bin/env python3
"""Calculate feature importances from a Random Forest."""

import numpy as np


def feature_importance(rf):
    """Return feature importances and sorted feature indices."""

    importances = rf.feature_importances_
    indices = np.argsort(importances)

    return importances, indices
