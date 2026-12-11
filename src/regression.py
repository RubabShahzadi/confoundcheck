
import pandas as pd
import statsmodels.api as sm


def run_regression(data, treatment, outcome, covariates=None):
    """
    Run an OLS regression model.

    Model:
        Y = beta0 + beta1*X + beta2*C1 + ... + error

    treatment: Independent variable (X)
    outcome: Dependent variable (Y)
    covariates: Measured adjustment variables
    """

    if covariates is None:
        covariates = []

    selected_columns = [treatment, outcome] + covariates

    # Keep only selected variables
    analysis_data = data[selected_columns].copy()

    # Convert selected variables to numeric
    for column in selected_columns:
        analysis_data[column] = pd.to_numeric(
            analysis_data[column],
            errors="coerce"
        )

    # Remove missing and infinite observations
    analysis_data = analysis_data.replace(
        [float("inf"), float("-inf")],
        float("nan")
    ).dropna()

    if len(analysis_data) < 5:
        raise ValueError(
            "At least 5 complete observations are required."
        )

    if analysis_data[treatment].nunique() < 2:
        raise ValueError(
            "Treatment variable must contain at least 2 unique values."
        )

    if analysis_data[outcome].nunique() < 2:
        raise ValueError(
            "Outcome variable must contain at least 2 unique values."
        )

    # Define independent and dependent variables
    X = analysis_data[[treatment] + covariates]
    y = analysis_data[outcome]

    # Add intercept
    X = sm.add_constant(X, has_constant="add")

    # Fit OLS regression
    model = sm.OLS(y, X).fit()

    # Extract treatment coefficient
    treatment_effect = model.params[treatment]

    confidence_interval = model.conf_int().loc[treatment]

    results = {
        "model": model,
        "coefficient": float(treatment_effect),
        "standard_error": float(model.bse[treatment]),
        "p_value": float(model.pvalues[treatment]),
        "ci_lower": float(confidence_interval.iloc[0]),
        "ci_upper": float(confidence_interval.iloc[1]),
        "r_squared": float(model.rsquared),
        "adjusted_r_squared": float(model.rsquared_adj),
        "observations": int(model.nobs),
        "summary": model.summary()
    }

    return results
