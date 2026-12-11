
import numpy as np
import pandas as pd


def calculate_sensitivity(
    data,
    treatment,
    outcome,
    covariates,
    treatment_strength,
    outcome_strength
):
    """
    Generic omitted-variable bias sensitivity analysis.

    Uses the partial-R2 parameterization associated
    with Cinelli and Hazlett (2020).

    This is NOT the Practical CI Algorithm of
    Knaeble and Hughes (2026).
    """

    if not 0 <= treatment_strength < 1:
        raise ValueError(
            "Treatment strength must be between 0 and 1."
        )

    if not 0 <= outcome_strength < 1:
        raise ValueError(
            "Outcome strength must be between 0 and 1."
        )

    if len(covariates) == 0:
        raise ValueError(
            "Select at least one measured covariate."
        )

    selected_columns = [treatment, outcome] + covariates

    analysis_data = data[selected_columns].copy()

    for column in selected_columns:
        analysis_data[column] = pd.to_numeric(
            analysis_data[column],
            errors="coerce"
        )

    analysis_data = analysis_data.replace(
        [np.inf, -np.inf],
        np.nan
    ).dropna()

    if len(analysis_data) < 10:
        raise ValueError(
            "At least 10 complete observations are required."
        )

    # Treatment and outcome arrays
    treatment_values = analysis_data[treatment].to_numpy(
        dtype=float
    )

    y = analysis_data[outcome].to_numpy(dtype=float)

    # Covariate matrix with intercept
    Z = analysis_data[covariates].to_numpy(dtype=float)

    Z = np.column_stack([
        np.ones(len(Z)),
        Z
    ])

    # Residualize treatment against measured covariates
    treatment_coefficients, _, _, _ = np.linalg.lstsq(
        Z,
        treatment_values,
        rcond=None
    )

    treatment_residual = (
        treatment_values - Z @ treatment_coefficients
    )

    # Regression design: treatment + covariates
    X = np.column_stack([
        np.ones(len(y)),
        treatment_values,
        analysis_data[covariates].to_numpy(dtype=float)
    ])

    coefficients, _, _, _ = np.linalg.lstsq(
        X,
        y,
        rcond=None
    )

    residuals = y - X @ coefficients

    treatment_coefficient = coefficients[1]

    treatment_residual_ss = np.sum(
        treatment_residual ** 2
    )

    residual_ss = np.sum(residuals ** 2)

    if treatment_residual_ss <= 1e-12:
        raise ValueError(
            "Treatment has insufficient variation "
            "after adjustment."
        )

    if residual_ss <= 1e-12:
        raise ValueError(
            "Outcome residual variation is insufficient."
        )

    # Generic partial-R2 omitted-variable bias bound
    bias_magnitude = (
        np.sqrt(
            (outcome_strength * treatment_strength)
            / (1 - treatment_strength)
        )
        *
        np.sqrt(
            residual_ss / treatment_residual_ss
        )
    )

    lower_estimate = (
        treatment_coefficient - bias_magnitude
    )

    upper_estimate = (
        treatment_coefficient + bias_magnitude
    )

    return {
        "baseline_coefficient": float(
            treatment_coefficient
        ),
        "bias_magnitude": float(bias_magnitude),
        "lower_estimate": float(lower_estimate),
        "upper_estimate": float(upper_estimate),
        "treatment_strength": float(treatment_strength),
        "outcome_strength": float(outcome_strength),
        "observations": len(analysis_data),
        "interpretation": (
            "Generic partial-R2 omitted-variable bias "
            "sensitivity range. The direction of bias "
            "is unknown. This is not a confidence interval "
            "or an implementation of a specific published algorithm."
        )
    }


def generate_sensitivity_grid(
    data,
    treatment,
    outcome,
    covariates,
    strength_values
):
    """
    Generate results for multiple partial-R2 combinations.
    """

    results = []

    for treatment_strength in strength_values:

        for outcome_strength in strength_values:

            result = calculate_sensitivity(
                data=data,
                treatment=treatment,
                outcome=outcome,
                covariates=covariates,
                treatment_strength=treatment_strength,
                outcome_strength=outcome_strength
            )

            results.append(result)

    return pd.DataFrame(results)


def calculate_robustness_value(
    treatment_coefficient,
    standard_error,
    degrees_freedom,
    q=1.0
):
    """
    Calculate the point-estimate Robustness Value
    using Cinelli and Hazlett (2020).

    q=1.0 means reducing the estimated coefficient to zero.
    This is not the confidence-interval robustness value.
    """

    if standard_error <= 0:
        raise ValueError("Standard error must be positive.")

    if degrees_freedom <= 0:
        raise ValueError("Degrees of freedom must be positive.")

    if not 0 < q <= 1:
        raise ValueError("q must be greater than 0 and at most 1.")

    t_statistic = abs(
        treatment_coefficient / standard_error
    )

    partial_f = q * t_statistic / np.sqrt(degrees_freedom)

    f_squared = partial_f ** 2

    robustness_value = (
        np.sqrt(f_squared ** 2 + 4 * f_squared)
        - f_squared
    ) / 2

    partial_r_squared = (
        t_statistic ** 2
        / (t_statistic ** 2 + degrees_freedom)
    )

    return {
        "robustness_value": float(robustness_value),
        "partial_r_squared": float(partial_r_squared),
        "t_statistic": float(t_statistic),
        "degrees_freedom": float(degrees_freedom),
        "target_reduction": float(q)
    }

