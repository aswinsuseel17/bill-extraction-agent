from langchain_community.llms import Ollama
import json


llm = Ollama(model="llama3")


def extract_bill_info(text):

    prompt = f"""
You are an information extraction system.

Extract the following fields from the bill text.

Fields:
- owner_name
- issuer
- amount
- date

Return ONLY valid JSON in this format:

{{
  "owner_name": "",
  "issuer": "",
  "amount": "",
  "date": ""
}}

Bill Text:
{text}
"""

    response = llm.invoke(prompt)

    try:
        data = json.loads(response)
    except:
        data = {
            "owner_name": None,
            "issuer": None,
            "amount": None,
            "date": None
        }

    return data