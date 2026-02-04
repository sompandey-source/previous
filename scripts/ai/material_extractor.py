from openai import AzureOpenAI
import os
import json
import re

# Azure OpenAI client
client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version="2025-01-01-preview",
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

STANDARD_MATERIALS = [
    "Pump", "Fan", "Pipe", "Valve", "Diffuser", "Grille",
    "Light", "Switch", "Socket"
]

STANDARD_CATEGORIES = [
    "HVAC Equipment", "Electrical Fixture", "Plumbing Component"
]

STANDARD_DISCIPLINES = [
    "Mechanical", "Electrical", "Plumbing", "HVAC"
]


def extract_material_info(boq_text: str) -> dict:
    """
    Extracts standardized material info from BOQ text using Azure OpenAI
    """

    prompt = f"""
You are an expert construction quantity surveyor.

From the BOQ text, choose the BEST match from the allowed lists.

Allowed materials:
{STANDARD_MATERIALS}

Allowed categories:
{STANDARD_CATEGORIES}

Allowed disciplines:
{STANDARD_DISCIPLINES}

Rules:
- material MUST be exactly one value from Allowed materials
- category MUST be exactly one value from Allowed categories
- discipline MUST be exactly one value from Allowed disciplines
- confidence between 0 and 1
- Return ONLY valid JSON

JSON keys:
material, category, discipline, confidence

BOQ text:
\"\"\"{boq_text}\"\"\"
"""

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "Return strict JSON only."},
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    raw = response.choices[0].message.content.strip()

    match = re.search(r"\{.*\}", raw, re.DOTALL)
    if not match:
        raise ValueError(f"No JSON found in response:\n{raw}")

    return json.loads(match.group())


if __name__ == "__main__":
    test_text = "Supply and installation of 3 HP centrifugal pump with base frame"
    result = extract_material_info(test_text)
    print("AI OUTPUT:", result)
