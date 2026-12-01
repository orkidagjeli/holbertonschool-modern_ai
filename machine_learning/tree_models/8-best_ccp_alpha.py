#!/usr/bin/env python3
"""Find the best ccp_alpha for pruning decision trees."""


def get_best_alpha(clfs, train_scores, test_scores, ccp_alphas):
    """Select the best pruning alpha and its corresponding classifier."""

    best_index = 0

    for i in range(1, len(clfs)):
        if test_scores[i] > test_scores[best_index]:
            best_index = i

        elif test_scores[i] == test_scores[best_index]:
            current_diff = abs(train_scores[i] - test_scores[i])
            best_diff = abs(
                train_scores[best_index] - test_scores[best_index]
            )

            if current_diff < best_diff:
                best_index = i

            elif current_diff == best_diff:
                if ccp_alphas[i] > ccp_alphas[best_index]:
                    best_index = i

    return ccp_alphas[best_index], clfs[best_index]
