# Day 6 (Part 3 of 4): Interactive Command-Line Interface (CLI) System

## 1. CLI Design & User Experience Architecture

The `src/cli_app.py` module delivers a production-ready, menu-driven command-line application engineered for academic advisors and instructors at **L&T EduTech**:

- **Defensive Boundary Validation:** Ensures all numerical entries ($G1, G2, \text{studytime}, \text{absences}, \text{failures}$) strictly observe real-world academic domain boundaries.
- **Graceful Defaults:** Allows instantaneous evaluation by defaulting optional demographic parameters.
- **Rich Terminal Advisory Cards:** Displays predicted score, $95\%$ confidence interval, binary pass/fail determination, 5-tier risk taxonomy, and tailored pedagogical recommendations.

## 2. Interactive Simulation Test Outputs

| Profile | G1 | G2 | StudyTime | Absences | Failures | Predicted Score | 95% CI | Status | Tier | Risk Level |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Demonstration Profile 1: Honors Candidate | 18.0 | 18.0 | 4 | 0 | 0 | 18.34 / 20 | [14.36, 20.0] | PASS | Distinction (Level A) | Negligible Risk |
| Demonstration Profile 2: Steady Average Student | 11.5 | 12.0 | 2 | 4 | 0 | 11.69 / 20 | [7.71, 15.66] | PASS | Satisfactory Pass (Level C) | Moderate Risk |
| Demonstration Profile 3: Borderline Academic Distress | 8.0 | 7.5 | 1 | 12 | 1 | 6.83 / 20 | [2.86, 10.81] | FAIL | Critical Failure (Level F) | Severe Dropout Risk |

## 3. Operational Readiness
The CLI system operates seamlessly both in human-interactive prompt mode (`python src/cli_app.py --interactive`) and automated simulation mode, ready for Part 4 batch pipeline evaluation.
