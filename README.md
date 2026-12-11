# ConfoundCheck

### Interactive Sensitivity Analysis of Unmeasured Confounding

ConfoundCheck is a research-oriented interactive platform designed to explore observational data, regression estimates, and the potential impact of unmeasured confounding.

## Overview

Observational studies may be affected by unmeasured confounding variables that influence both treatment and outcome. ConfoundCheck provides an interactive environment to examine observed treatment–outcome relationships and explore hypothetical omitted-variable bias under different assumptions.

## Key Features

- Upload observational datasets in CSV format.
- Explore dataset structure, missing values, and duplicate records.
- Configure treatment, outcome, and measured covariates.
- Perform baseline regression analysis.
- Examine treatment coefficients, p-values, R-squared, and confidence intervals.
- Explore hypothetical unmeasured confounding using Partial R-squared assumptions.
- Visualize sensitivity analysis results through an interactive analysis grid.

## Research Workflow

Observational Data → Regression Adjustment → Treatment Effect Estimation → Unmeasured Confounding Assessment → Sensitivity Analysis

## Technology

- Python
- Streamlit
- Statistical Modeling
- Regression Analysis
- Data Visualization

## Project Structure

```text
ConfoundCheck/
├── app.py
├── data/
│   └── sample_data.csv
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── regression.py
│   ├── sensitivity.py
│   └── visualization.py
├── requirements.txt
└── .gitignore
```

## Run Locally

Clone the repository:

```bash
git clone https://github.com/RubabShahzadi/confoundcheck.git
cd confoundcheck
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## Important Statistical Disclaimer

The sensitivity analysis is an illustrative generic partial-R²-based omitted-variable-bias analysis. It is not an implementation of a specific published algorithm, and its displayed sensitivity range is not a confidence interval.

Results depend on modeling assumptions. Statistical association alone does not establish causation.

## Author

**Rubab Shahzadi**

Computer Science | AI & Machine Learning | Statistical Analysis

- GitHub: https://github.com/RubabShahzadi

---

*ConfoundCheck — Research Prototype for Observational Data Analysis.*
