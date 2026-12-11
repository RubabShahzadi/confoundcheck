
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd



def create_sensitivity_chart(results):
    """
    Create an interactive heatmap showing how
    assumed confounding strengths affect bias magnitude.
    """

    heatmap_data = results.pivot(
        index="outcome_strength",
        columns="treatment_strength",
        values="bias_magnitude"
    )

    fig = go.Figure(
        data=go.Heatmap(
            x=heatmap_data.columns.tolist(),
            y=heatmap_data.index.tolist(),
            z=heatmap_data.values,
            colorscale="Viridis",
            colorbar=dict(
                title="Bias Magnitude"
            ),
            hovertemplate=(
                "Treatment Partial R²: %{x:.0%}<br>"
                "Outcome Partial R²: %{y:.0%}<br>"
                "Bias Magnitude: %{z:.4f}"
                "<extra></extra>"
            )
        )
    )

    fig.update_layout(
        title="Sensitivity to Assumed Unmeasured Confounding",
        xaxis_title="Treatment Partial R²",
        yaxis_title="Outcome Partial R²",
        template="plotly_white",
        height=550
    )

    fig.update_xaxes(
        tickformat=".0%"
    )

    fig.update_yaxes(
        tickformat=".0%"
    )

    return fig


def create_coefficient_chart(regression_results):
    """
    Display treatment coefficient and its 95% confidence interval.
    """

    coefficient = regression_results["coefficient"]
    lower = regression_results["ci_lower"]
    upper = regression_results["ci_upper"]

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=[coefficient],
            y=["Treatment Effect Estimate"],
            mode="markers",
            marker=dict(size=14),
            error_x=dict(
                type="data",
                symmetric=False,
                array=[upper - coefficient],
                arrayminus=[coefficient - lower],
                thickness=2,
                width=8
            ),
            name="OLS Estimate"
        )
    )

    fig.add_vline(
        x=0,
        line_dash="dash",
        annotation_text="Zero"
    )

    fig.update_layout(
        title="Treatment Coefficient with 95% Confidence Interval",
        xaxis_title="Estimated Coefficient",
        yaxis_title="",
        template="plotly_white",
        height=350
    )

    return fig


def create_dataset_chart(data, treatment, outcome):
    """
    Show the observed relationship between treatment and outcome.
    """

    fig = px.scatter(
        data,
        x=treatment,
        y=outcome,
        trendline="ols",
        title=f"{treatment} vs {outcome}",
        labels={
            treatment: treatment,
            outcome: outcome
        }
    )

    fig.update_layout(
        template="plotly_white",
        height=450
    )

    return fig
