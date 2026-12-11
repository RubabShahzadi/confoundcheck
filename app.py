
import streamlit as st
import pandas as pd
import numpy as np

from src.data_loader import (
    load_csv,
    get_dataset_summary,
    validate_dataset
)

from src.regression import run_regression

from src.sensitivity import (
    calculate_sensitivity,
    generate_sensitivity_grid
)

from src.visualization import (
    create_sensitivity_chart,
    create_coefficient_chart,
    create_dataset_chart
)


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="ConfoundCheck",
    page_icon="🔬",
    layout="wide"
)


# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>
    .main-title {
        font-size: 36px;
        font-weight: 700;
        color: #2563EB;
    }

    .subtitle {
        font-size: 17px;
        color: #64748b;
    }

    .section-title {
        font-size: 23px;
        font-weight: 600;
    }

    div[data-testid="stMetric"] {
        background-color: rgba(128, 128, 128, 0.08);
        padding: 15px;
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">🔬 ConfoundCheck</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Interactive Sensitivity Analysis of Unmeasured Confounding'
    '</div>',
    unsafe_allow_html=True
)

st.write(
    "A research-oriented platform for exploring "
    "observational data, regression estimates, and "
    "potential unmeasured confounding."
)

st.divider()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("ConfoundCheck")

st.sidebar.markdown("### Research Workspace")

st.sidebar.info(
    "Upload observational data and configure "
    "your statistical analysis."
)

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV Dataset",
    type=["csv"]
)


# --------------------------------------------------
# DATASET LOADING
# --------------------------------------------------

if uploaded_file is None:

    st.title("Welcome to ConfoundCheck")

    st.write(
        "Start your analysis by uploading an observational "
        "dataset in CSV format."
    )

    st.info(
        "Your dataset should contain numerical treatment, "
        "outcome, and covariate variables."
    )

    st.subheader("Analysis Workflow")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 01")
        st.write("Upload Dataset")
        st.caption("Import your observational data.")

    with col2:
        st.markdown("### 02")
        st.write("Configure Model")
        st.caption("Select treatment, outcome and covariates.")

    with col3:
        st.markdown("### 03")
        st.write("Explore Results")
        st.caption("Analyze regression and sensitivity.")

    st.stop()


data = load_csv(uploaded_file)


if data is None:
    st.stop()


if not validate_dataset(data):
    st.stop()


# --------------------------------------------------
# DATASET OVERVIEW
# --------------------------------------------------

st.header("Dataset Overview")

summary = get_dataset_summary(data)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Observations", summary["rows"])
col2.metric("Variables", summary["columns"])
col3.metric("Missing Values", summary["missing_values"])
col4.metric("Duplicate Rows", summary["duplicate_rows"])


with st.expander("Preview Dataset", expanded=True):

    st.dataframe(
        data.head(20),
        use_container_width=True
    )


with st.expander("Dataset Information"):

    info_df = pd.DataFrame({
        "Column": data.columns,
        "Data Type": data.dtypes.astype(str).values,
        "Missing Values": data.isnull().sum().values,
        "Unique Values": data.nunique().values
    })

    st.dataframe(
        info_df,
        use_container_width=True
    )


st.divider()


# --------------------------------------------------
# VARIABLE SELECTION
# --------------------------------------------------

st.header("Configure Statistical Model")

numeric_columns = data.select_dtypes(
    include=np.number
).columns.tolist()

if len(numeric_columns) < 2:

    st.error(
        "At least two numerical columns are required "
        "for regression analysis."
    )

    st.stop()


col1, col2 = st.columns(2)

with col1:

    treatment = st.selectbox(
        "Select Treatment Variable (X)",
        numeric_columns
    )

with col2:

    outcome_options = [
        column for column in numeric_columns
        if column != treatment
    ]

    outcome = st.selectbox(
        "Select Outcome Variable (Y)",
        outcome_options
    )


covariate_options = [
    column for column in numeric_columns
    if column not in [treatment, outcome]
]

covariates = st.multiselect(
    "Select Measured Covariates",
    covariate_options
)

st.caption(
    "Covariates are measured variables included "
    "in the adjusted regression model."
)


# --------------------------------------------------
# REGRESSION ANALYSIS
# --------------------------------------------------

st.divider()

st.header("Baseline Regression Analysis")

st.write(
    "Estimate the observed treatment-outcome relationship "
    "while adjusting for selected measured covariates."
)

run_analysis = st.button(
    "Run Regression Analysis",
    type="primary",
    use_container_width=True
)


if run_analysis:

    try:

        regression_results = run_regression(
            data=data,
            treatment=treatment,
            outcome=outcome,
            covariates=covariates
        )

        st.session_state["regression_results"] = regression_results
        st.session_state["analysis_data"] = data
        st.session_state["treatment"] = treatment
        st.session_state["outcome"] = outcome
        st.session_state["covariates"] = covariates

    except Exception as error:

        st.error(f"Regression failed: {error}")


# --------------------------------------------------
# DISPLAY REGRESSION RESULTS
# --------------------------------------------------

if "regression_results" in st.session_state:

    results = st.session_state["regression_results"]

    st.subheader("Regression Results")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Treatment Coefficient",
        f"{results['coefficient']:.4f}"
    )

    col2.metric(
        "P-value",
        f"{results['p_value']:.4f}"
    )

    col3.metric(
        "R-squared",
        f"{results['r_squared']:.4f}"
    )

    col4.metric(
        "Observations",
        results["observations"]
    )

    st.write(
        f"95% Confidence Interval: "
        f"[{results['ci_lower']:.4f}, "
        f"{results['ci_upper']:.4f}]"
    )

    st.plotly_chart(
        create_coefficient_chart(results),
        use_container_width=True
    )

    st.subheader("Observed Treatment-Outcome Relationship")

    st.plotly_chart(
        create_dataset_chart(
            st.session_state["analysis_data"],
            st.session_state["treatment"],
            st.session_state["outcome"]
        ),
        use_container_width=True
    )

    with st.expander("Full Regression Summary"):

        st.text(results["summary"].as_text())


    # --------------------------------------------------
    # SENSITIVITY ANALYSIS
    # --------------------------------------------------

    st.divider()

    st.header("Unmeasured Confounding Sensitivity Analysis")

    st.write(
        """
        Explore hypothetical strengths of an omitted confounder
        and examine how the estimated treatment coefficient
        could be affected.
        """
    )

    st.warning(
        "This is an illustrative omitted-variable bias sensitivity analysis. "
        "It is not an implementation of a specific published algorithm, "
        "and the displayed range is not a confidence interval."
    )

    strength_labels = {
        "0.01 (1%)": 0.01,
        "0.05 (5%)": 0.05,
        "0.10 (10%)": 0.10,
        "0.20 (20%)": 0.20,
        "0.30 (30%)": 0.30,
        "0.50 (50%)": 0.50
    }

    col1, col2 = st.columns(2)

    with col1:

        treatment_strength_label = st.selectbox(
            "Assumed Confounder-Treatment Partial R²",
            list(strength_labels.keys()),
            index=2
        )

    with col2:

        outcome_strength_label = st.selectbox(
            "Assumed Confounder-Outcome Partial R²",
            list(strength_labels.keys()),
            index=2
        )

    treatment_strength = strength_labels[
        treatment_strength_label
    ]

    outcome_strength = strength_labels[
        outcome_strength_label
    ]

    if not covariates:

        st.warning(
            "Select at least one measured covariate "
            "before running this sensitivity analysis."
        )

    else:

        run_sensitivity = st.button(
            "Run Sensitivity Analysis",
            use_container_width=True
        )

        if run_sensitivity:

            try:

                sensitivity_results = calculate_sensitivity(
                    data=st.session_state["analysis_data"],
                    treatment=st.session_state["treatment"],
                    outcome=st.session_state["outcome"],
                    covariates=st.session_state["covariates"],
                    treatment_strength=treatment_strength,
                    outcome_strength=outcome_strength
                )

                st.session_state["sensitivity_results"] = (
                    sensitivity_results
                )

            except Exception as error:

                st.error(f"Sensitivity analysis failed: {error}")


    if "sensitivity_results" in st.session_state:

        sensitivity = st.session_state["sensitivity_results"]

        st.subheader("Sensitivity Results")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Baseline Estimate",
            f"{sensitivity['baseline_coefficient']:.4f}"
        )

        col2.metric(
            "Estimated Bias Magnitude",
            f"{sensitivity['bias_magnitude']:.4f}"
        )

        col3.metric(
            "Sensitivity Lower Estimate",
            f"{sensitivity['lower_estimate']:.4f}"
        )

        st.write(
            f"Illustrative upper estimate: "
            f"{sensitivity['upper_estimate']:.4f}"
        )

        st.info(sensitivity["interpretation"])


        st.subheader("Sensitivity Analysis Grid")

        st.write(
            "Explore how different assumed treatment and outcome "
            "partial R-squared values affect the estimated "
            "omitted-variable bias."
        )

        strength_values = [
            0.05, 0.10, 0.20, 0.30, 0.40, 0.50
        ]

        try:

            grid_results = generate_sensitivity_grid(
                data=st.session_state["analysis_data"],
                treatment=st.session_state["treatment"],
                outcome=st.session_state["outcome"],
                covariates=st.session_state["covariates"],
                strength_values=strength_values
            )

            st.plotly_chart(
                create_sensitivity_chart(grid_results),
                use_container_width=True
            )

            st.dataframe(
                grid_results.round(4),
                use_container_width=True
            )

        except Exception as error:

            st.error(
                f"Unable to generate sensitivity grid: {error}"
            )



# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "ConfoundCheck | Research Prototype | "
    "Observational Data Analysis"
)

st.caption(
    "Statistical results are exploratory and depend "
    "on modeling assumptions. Association alone does "
    "not establish causation."
)
