import streamlit as st
import pandas as pd

from pdf_loader import load_pdfs
from llm_extractor import extract_bill_info


st.title("Bill Information Extraction Agent")

uploaded_files = st.file_uploader(
    "Upload Bill PDFs",
    type=["pdf"],
    accept_multiple_files=True
)

if st.button("Extract Information"):

    if not uploaded_files:
        st.warning("Please upload PDF files")

    else:

        documents = load_pdfs(uploaded_files)

        results = []

        for doc in documents:

            if "error" in doc:
                continue

            text = doc["text"]

            extracted = extract_bill_info(text)

            results.append(extracted)

        if results:

            df = pd.DataFrame(results)

            st.subheader("Extracted Records")
            st.dataframe(df)

            st.subheader("JSON Output")
            st.json(results)

        else:
            st.error("No data extracted")