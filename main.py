import streamlit as st
import pandas as pd
import io

st.title("Data Cleaner")

def download(cleaned_file, file_name):
    st.download_button(
        label="Download Cleaned File",
        data=cleaned_file,
        file_name=file_name,
    )

def replace(df):
    custom_value = st.text_input("Enter value to replace nulls:", "NULL")
    return df.fillna(custom_value)

def remove_duplicates(df):
    return df.drop_duplicates()

def remove_missing(df):
    return df.dropna()

def convert_lower(df, columns):
    for col in columns:
        if df[col].dtype == 'object':
            df[col] = df[col].str.lower()
        else:
            st.warning(f"{col} is not a text column")
    return df

def delete_columns(df, cols):
    return df.drop(columns=cols, errors='ignore')

def sort_column(df, col, order):
    ascending = True if order == "Ascending" else False
    return df.sort_values(by=col, ascending=ascending)

def capitalize(df, cols):
    for col in cols:
        if df[col].dtype == 'object':
            df[col] = df[col].str.capitalize()
    return df

uploaded_file = st.file_uploader("Upload CSV or Excel", type=["csv", "xlsx"])

if uploaded_file is not None:
    
    if uploaded_file.name.endswith("csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.success("File uploaded successfully!")

    st.subheader("Original Data")
    st.dataframe(df)

    options = st.multiselect("Select Cleaning Options", [
        "Replace Nulls",
        "Remove Duplicates",
        "Remove Missing Rows",
        "Lowercase",
        "Delete Columns",
        "Sort",
        "Capitalize"
    ])

    if "Replace Nulls" in options:
        df = replace(df)

    if "Remove Duplicates" in options:
        df = remove_duplicates(df)

    if "Remove Missing Rows" in options:
        df = remove_missing(df)

    if "Lowercase" in options:
        cols = st.multiselect("Select columns", df.columns)
        df = convert_lower(df, cols)

    if "Delete Columns" in options:
        cols = st.multiselect("Select columns to delete", df.columns)
        df = delete_columns(df, cols)

    if "Sort" in options:
        col = st.selectbox("Select column", df.columns)
        order = st.radio("Order", ["Ascending", "Descending"])
        df = sort_column(df, col, order)

    if "Capitalize" in options:
        cols = st.multiselect("Select columns to capitalize", df.columns)
        df = capitalize(df, cols)

    st.subheader("Cleaned Data")
    st.dataframe(df)

    buffer = io.BytesIO()

    if uploaded_file.name.endswith("csv"):
        df.to_csv(buffer, index=False)
        file_name = "cleaned_data.csv"
    else:
        df.to_excel(buffer, index=False)
        file_name = "cleaned_data.xlsx"

    download(buffer, file_name)

st.sidebar.title("About")
st.sidebar.info("""
This app allows you to clean your dataset easily.

Features:
- Replace missing values
- Remove duplicates
- Delete columns
- Convert text
- Sort data
- Download cleaned file
""")