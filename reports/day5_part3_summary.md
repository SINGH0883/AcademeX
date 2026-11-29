# Day 5 (Part 3 of 4): Classification Performance Metrics & ROC/AUC Analysis

## 1. Executive Classification Performance Summary

We analyzed the classification properties of the continuous predictions discretized at $G3 \ge 10.0$:

| Metric | Formula | Value | Interpretation |
| :--- | ---: | ---: | ---: |
| Accuracy | (TP + TN) / Total | 0.8228 | 82.3% total correct classifications |
| Precision (PPV) | TP / (TP + FP) | 1.0000 | 100.0% of students predicted to pass actually passed (Zero FP) |
| Recall (Sensitivity) | TP / (TP + FN) | 0.7358 | 73.6% of all passing students were successfully caught |
| Specificity (TNR) | TN / (TN + FP) | 1.0000 | 100.0% flawless detection of failing students |
| F1-Score | 2 * (P * R) / (P + R) | 0.8478 | Harmonic mean balancing precision and recall |
| Balanced Accuracy | (Sensitivity + Specificity) / 2 | 0.8679 | Robust against class distribution skew |
| Matthews Corr (MCC) | Correlation coefficient | 0.6916 | High overall binary predictive association |
| ROC Area Under Curve (AUC) | Integral of TPR over FPR | 0.9565 | Exceptional discriminatory capability across all thresholds |
| PR Area Under Curve (Avg Prec) | Integral of Precision over Recall | 0.9801 | High positive predictive integrity across recall rates |

## 2. In-Depth Metric Interpretations

1. **Perfect Precision (100.0%):**
   - The model achieved a False Positive rate of **0.0%**, yielding a Precision of **1.0000**.
   - *Pedagogical meaning:* Every single student whom the model predicted would pass successfully passed the examination. No at-risk student was left in a dangerous state of false complacency.

2. **Flawless Specificity (100.0%):**
   - Specificity reaches **1.0000** ($26/26$ failing students correctly flagged).
   - The model acts as an uncompromising safety net, identifying 100% of the students who end up failing.

3. **High Discriminatory Power (ROC AUC = 0.9565, PR AUC = 0.9801):**
   - The Area Under the ROC Curve of **0.9565** confirms near-optimal discriminatory separation across the entire spectrum of decision cutoffs.
   - The Precision-Recall Area of **0.9801** dramatically exceeds the random baseline (67.1%).

4. **Balanced Trade-off & F1-Score (0.8478):**
   - With Recall at **73.58%** and Precision at **100.0%**, the resulting F1-Score of **0.8478** confirms high operational reliability.

## 3. Threshold Calibration Insights

As shown in `figures/day5_part3_roc_pr_curves.png` (Panel C):
- At the standard cutoff of $10.0$, the model attains peak precision ($1.0000$) and balanced accuracy.
- Lowering the decision cutoff to $8.5$ increases Recall to $pprox 92\%$ with minor sacrifice in precision.
- This flexibility enables institutional administrators at L&T EduTech to adjust the decision boundary depending on resource constraints for tutoring and intervention programs.
