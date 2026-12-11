
import pandas as pd
import streamlit as st


def load_csv(uploaded_file):
    """
    Load an uploaded CSV dataset.
    """

    try:
        data = pd.read_csv(uploaded_file)

        if data.empty:
            st.error("The uploaded dataset is empty.")
            return None

        return data

    except Exception as error:
        st.error(f"Unable to read CSV file: {error}")
        return None


def get_dataset_summary(data):
    """
    Generate a summary of the uploaded dataset.
    """

    summary = {
        "rows": data.shape[0],
        "columns": data.shape[1],
        "missing_values": int(data.isnull().sum().sum()),
        "duplicate_rows": int(data.duplicated().sum()),
        "column_names": data.columns.tolist()
    }

    return summary


def validate_dataset(data):
    """
    Validate dataset before statistical analysis.
    """

    if data is None or data.empty:
        return False

    if data.shape[0] < 5:
        st.warning(
            "The dataset contains very few observations. "
            "Statistical results may be unreliable."
        )
        return False

    if data.columns.duplicated().any():
        st.error("Duplicate column names were detected.")
        return False

    return True
