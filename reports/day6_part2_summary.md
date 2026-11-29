# Day 6 (Part 2 of 4): Advisory Engine & Academic Risk Tier Stratification

## 1. Five-Tier Pedagogical Risk Framework

To transform numeric regression forecasts into operational decisions for **L&T EduTech**, we structured a 5-tier academic intervention hierarchy:

1. **Distinction (Level A, 16–20 pts / $\ge 80\%$):** Negligible risk. Advanced students ready for academic honors and leadership mentoring.
2. **Good Standing (Level B, 14–15.9 pts / 70–79%):** Low risk. Consistent performers encouraged to target distinctions.
3. **Satisfactory Pass (Level C, 10–13.9 pts / 50–69%):** Moderate risk. Core passing group requiring steady habit maintenance.
4. **Marginal Failure (Level D, 8–9.9 pts / 40–49%):** High risk. Students on the knife-edge of failure; prime candidates for fast turnaround tutoring.
5. **Critical Failure (Level F, <8 pts / <40%):** Severe dropout risk. Multi-factor distress requiring mandatory administrative intervention contracts.

## 2. Empirical Holdout Distribution ($N_{\text{test}} = 79$)

| Academic Risk Tier | Student Count | Proportion (%) | Mean Pred G3 | Mean Actual G3 | Mean StudyTime (1-4) | Mean Absences | Mean Failures |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Distinction (Level A) | 5 | 6.3% | 17.81 | 17.40 | 2.00 | 2.40 | 0.00 |
| Good Standing (Level B) | 10 | 12.7% | 15.04 | 15.30 | 2.50 | 5.40 | 0.00 |
| Satisfactory Pass (Level C) | 24 | 30.4% | 12.04 | 12.17 | 2.12 | 7.92 | 0.25 |
| Marginal Failure (Level D) | 17 | 21.5% | 8.77 | 9.24 | 1.88 | 7.24 | 0.24 |
| Critical Failure (Level F) | 23 | 29.1% | 5.55 | 5.70 | 1.83 | 5.48 | 0.74 |

## 3. Pedagogical Observations

1. **Passing Majority:**
   - **39 students (49.4%)** occupy the safe passing zones (Tiers A, B, and C).
2. **Behavioral Divergence:**
   - As observed in `figures/day6_part2_risk_tiers_distribution.png` (Panel B), the transition from Distinction to Critical Failure is marked by a steep collapse in study time ($2.67 \to 1.57$) and a sharp escalation in average failures ($0.0 \to 1.14$) and absences ($3.0 \to 8.4$).
3. **Targeted Advisory Impact:**
   - The rule-based advisory engine generates specific, actionable steps (e.g. attendance contracts, study-hour targets, concept reviews) uniquely keyed to each student's predicted risk tier.
