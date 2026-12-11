# ConfoundCheck
### An Interactive Platform for Sensitivity Analysis of Unmeasured Confounding

ConfoundCheck is a Python-based research prototype designed to explore observational datasets, estimate adjusted treatment–outcome associations, and investigate the potential influence of unmeasured confounding through Partial R-squared (Partial R²)-based sensitivity analysis.

The platform provides an interactive environment for regression modeling, statistical exploration, and visualization of hypothetical omitted-variable bias under different confounding assumptions.

---

## Overview

Observational studies are often subject to unmeasured confounding, where unobserved variables may influence both treatment and outcome. When these variables are not accounted for, estimated treatment–outcome relationships may be biased.

ConfoundCheck aims to make this challenge more accessible through an interactive analytical workflow. Users can upload observational datasets, configure regression models, examine adjusted estimates, and explore how hypothetical unmeasured confounders may affect the estimated treatment coefficient.

## Key Features

- **Dataset Management:** Upload CSV datasets and explore their structure, dimensions, missing values, and duplicate records.
- **Variable Configuration:** Select treatment, outcome, and measured covariates for regression analysis.
- **Baseline Regression:** Perform Ordinary Least Squares (OLS) regression with adjustment for selected measured covariates.
- **Statistical Reporting:** Examine treatment coefficients, standard errors, p-values, R-squared, adjusted R-squared, and 95% confidence intervals.
- **Sensitivity Analysis:** Investigate hypothetical unmeasured confounding using treatment and outcome Partial R² assumptions.
- **Interactive Visualization:** Explore the potential magnitude of omitted-variable bias through sensitivity results and an interactive heatmap.
- **Model Summary:** Access detailed regression output for further statistical examination.

## Analytical Workflow

The application follows a structured analytical workflow:

1. **Data Upload:** Import an observational dataset in CSV format.
2. **Dataset Exploration:** Examine dataset characteristics and data quality.
3. **Variable Selection:** Define the treatment, outcome, and measured covariates.
4. **Regression Modeling:** Estimate the adjusted treatment–outcome association using OLS regression.
5. **Confounding Assessment:** Specify hypothetical Partial R² strengths for an unmeasured confounder.
6. **Sensitivity Analysis:** Calculate an illustrative omitted-variable bias range.
7. **Visualization:** Examine how different confounding assumptions influence the estimated bias.

## Statistical Methodology

### 1. Baseline Regression Analysis

ConfoundCheck uses Ordinary Least Squares (OLS) regression to estimate the relationship between a treatment variable and an outcome while adjusting for selected measured covariates.

The model can be expressed as:

\[
Y = \beta_0 + \beta_1 D + \sum_{j=1}^{p}\gamma_j C_j + \epsilon
\]

Where:

- \(Y\) represents the outcome variable.
- \(D\) represents the treatment variable.
- \(C_j\) represents measured covariates.
- \(\beta_1\) represents the adjusted treatment coefficient.
- \(\epsilon\) represents the error term.

### 2. Sensitivity Analysis for Unmeasured Confounding

The sensitivity module uses a generic partial-R²-based omitted-variable-bias framework inspired by the work of Cinelli and Hazlett (2020).

It considers two sensitivity parameters:

- **Treatment Partial R²:** The assumed strength of association between a hypothetical omitted confounder and the treatment, conditional on measured covariates.
- **Outcome Partial R²:** The assumed strength of association between a hypothetical omitted confounder and the outcome, conditional on the treatment and measured covariates.

These parameters are used to calculate an illustrative bias magnitude and examine how the estimated treatment coefficient may change under different confounding assumptions.

### 3. Sensitivity Visualization

The interactive heatmap displays the estimated omitted-variable bias magnitude across different combinations of treatment and outcome Partial R² values.

This visualization enables users to compare hypothetical confounding scenarios and investigate the sensitivity of their regression estimates.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive application interface |
| Pandas | Dataset processing and manipulation |
| NumPy | Numerical computation |
| Statsmodels | Statistical regression modeling |
| SciPy | Scientific computing |
| Plotly | Interactive data visualization |
| Scikit-learn | Machine learning utilities and potential extensions |

## Project Structure

```text
ConfoundCheck/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── data/
│   └── sample_data.csv
│
└── src/
    ├── __init__.py
    ├── data_loader.py
    ├── regression.py
    ├── sensitivity.py
    └── visualization.py
```

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- pip package manager

### 1. Clone the Repository

```bash
git clone https://github.com/RubabShahzadi/confoundcheck.git
cd confoundcheck
```

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate the environment:

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Launch the Application

```bash
streamlit run app.py
```

The application will open in your default browser.

## Sample Dataset

A small illustrative dataset is included in the `data/` directory to demonstrate dataset uploading, variable selection, regression modeling, and sensitivity analysis.

The sample dataset is intended for software demonstration and testing rather than empirical research conclusions.

## Statistical Limitations and Disclaimer

ConfoundCheck is an exploratory research prototype and should not be interpreted as a validated causal inference system.

- The baseline OLS model estimates adjusted statistical associations; it does not independently establish causality.
- Sensitivity analysis depends on hypothetical Partial R² assumptions rather than directly observed unmeasured confounders.
- The displayed sensitivity range is an illustrative omitted-variable-bias range, not a confidence interval.
- The direction of omitted-variable bias is not determined by the displayed range.
- Results depend on data quality, variable selection, model specification, and underlying statistical assumptions.
- Further methodological validation and evaluation on appropriate observational datasets are necessary before research or practical deployment.

The current implementation is a generic Partial R²-based omitted-variable-bias sensitivity analysis, not an implementation of a specific published sensitivity-analysis algorithm.

## Future Development

Potential directions for extending the platform include:

- Additional sensitivity-analysis methodologies.
- Support for categorical variables and more flexible regression specifications.
- Regression diagnostics and model validation.
- Robustness analysis and additional statistical measures.
- Evaluation using larger real-world observational datasets.
- Enhanced visualization and analytical reporting.

## Author

**Rubab Shahzadi**

Computer Science Graduate | AI & Machine Learning | Statistical Analysis

- **GitHub:** [RubabShahzadi](https://github.com/RubabShahzadi)
- **Project Repository:** [ConfoundCheck](https://github.com/RubabShahzadi/confoundcheck)

---

*ConfoundCheck — Exploring the Sensitivity of Observational Regression Estimates to Unmeasured Confounding.*
