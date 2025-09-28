import streamlit as st
import pandas as pd
from io import BytesIO

st.set_page_config(page_title="Excel/CSV Data Cleaner", page_icon="🧹", layout="centered")

st.title("🧹 One-Click Excel/CSV Data Cleaner")
st.write("Upload your messy file → Get a clean version in seconds!")

# Upload file
uploaded_file = st.file_uploader("Upload Excel or CSV", type=["csv", "xlsx"])

def clean_data(df):
    # Remove duplicates
    df = df.drop_duplicates()

    # Fill missing values
    df = df.fillna("N/A")

    # Standardize date columns
    for col in df.columns:
        if "date" in col.lower():
            try:
                df[col] = pd.to_datetime(df[col], errors="coerce").dt.strftime("%d-%m-%Y")
            except:
                pass
    
    # Trim spaces + lowercase text
    for col in df.select_dtypes(include="object"):
        df[col] = df[col].str.strip().str.lower()

    return df

def to_excel(df):
    output = BytesIO()
    with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
        df.to_excel(writer, index=False)
    return output.getvalue()

if uploaded_file is not None:
    # Load file
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.subheader("Preview of Original Data")
    st.dataframe(df.head())

    # Clean button
    if st.button("Clean My Data"):
        cleaned_df = clean_data(df)

        st.subheader("Preview of Cleaned Data")
        st.dataframe(cleaned_df.head())

        # Download cleaned file
        st.download_button(
            label="📥 Download Cleaned File",
            data=to_excel(cleaned_df),
            file_name="cleaned_data.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )
