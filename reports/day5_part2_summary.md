# Day 5 (Part 2 of 4): Passing Threshold Discretization & Confusion Matrix

## 1. Discretization Framework & Methodology

In academic analytics, predicting exact continuous exam scores ($G3 \in [0, 20]$) is highly informative, but institutional intervention policies require discrete pass/fail determinations. Under the Portuguese secondary school curriculum:
- **Passing Threshold:** $G3 \ge 10$ (out of 20 points).
- **Failing / At-Risk:** $G3 < 10$.

By applying this threshold to both ground-truth final grades ($y$) and regularized Lasso predictions ($\hat{y}$), we map regression outputs into a rigorous $2 \times 2$ **Confusion Matrix**:

$$\hat{y}_{\text{class}} = 1 \text{ if } \hat{y} \ge 10.0 \text{ else } 0$$

## 2. Confusion Matrix Results ($N_{\text{test}} = 79$)

| Quadrant | Actual Class | Predicted Class | Count | Percentage | Pedagogical Meaning |
| :--- | ---: | ---: | ---: | ---: | ---: |
| True Negative (TN) | Fail (<10) | Fail (<10) | 26 | 32.91% | Correctly identified at-risk / failing students for timely intervention |
| False Positive (FP) | Fail (<10) | Pass (>=10) | 0 | 0.00% | Type I error: At-risk students falsely predicted safe (High institutional risk) |
| False Negative (FN) | Pass (>=10) | Fail (<10) | 14 | 17.72% | Type II error: Passing students falsely flagged as failing (Over-cautious alarm) |
| True Positive (TP) | Pass (>=10) | Pass (>=10) | 39 | 49.37% | Correctly identified academically proficient students |

### Summary Statistics:
- **Overall Classification Accuracy:** **82.28%** (65 of 79 students correctly classified).
- **True Positives (TP):** **39** students (49.4%) who actually passed were correctly predicted to pass.
- **True Negatives (TN):** **26** students (32.9%) who actually failed were correctly detected as failing.
- **False Positives (FP):** **0** students (0.0%) who actually failed were falsely predicted to pass.
- **False Negatives (FN):** **14** students (17.7%) who passed were flagged as failing.

## 3. Quadrant Deep-Dive & Visual Interpretation

In `figures/day5_part2_confusion_matrix.png`:
- **Panel A (Heatmap):** Illustrates the dominant diagonal concentration ($65/79 = 82.3\%$), showing that the continuous Lasso regressor converts seamlessly into a highly reliable binary classifier.
- **Panel B (Quadrant Scatter):** Displays how predictions cluster around the $(10, 10)$ decision boundary. Misclassifications occur strictly within the narrow marginal zone ($8.5 \le G3 \le 11.0$), demonstrating that large classification blunders are absent.

This discrete matrix provides the exact empirical input required for Day 5 Part 3 (Precision, Recall, F1-Score, and ROC/AUC analysis).
