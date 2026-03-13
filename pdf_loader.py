import pdfplumber

def load_pdfs(uploaded_files):

    documents = []

    for file in uploaded_files:

        try:
            with pdfplumber.open(file) as pdf:

                text = ""

                for page in pdf.pages:
                    page_text = page.extract_text()

                    if page_text:
                        text += page_text + "\n"

                documents.append({
                    "filename": file.name,
                    "text": text
                })

        except Exception as e:

            documents.append({
                "filename": file.name,
                "error": str(e)
            })

    return documents