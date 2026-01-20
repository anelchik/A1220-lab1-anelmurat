# gpt.py
import json
from openai import OpenAI

client = OpenAI()

CATEGORIES = [
    "Meals",
    "Transport",
    "Lodging",
    "Office Supplies",
    "Entertainment",
    "Other",
]


def normalize_amount(data):
    """Normalize the `amount` field in the extracted data to a float.

    Removes a '$' symbol if present, removes commas, strips whitespace, and
    converts the value to a float. Updates the dictionary in-place.

    Args:
        data (dict): Extracted receipt information.

    Returns:
        dict: Updated data with `amount` normalized to float when possible.
    """
    if not isinstance(data, dict):
        return data

    amount = data.get("amount")

    # If missing, nothing to normalize
    if amount is None:
        return data

    # Already numeric
    if isinstance(amount, (int, float)):
        data["amount"] = float(amount)
        return data

    # String amount
    if isinstance(amount, str):
        cleaned = amount.replace("$", "").replace(",", "").strip()

        # Handle leading decimal like ".30"
        if cleaned.startswith("."):
            cleaned = "0" + cleaned

        try:
            data["amount"] = float(cleaned)
        except ValueError:
            data["amount"] = None

    return data


def extract_receipt_info(image_b64):
    """Extract receipt information from a base64-encoded image using GPT.

    Args:
        image_b64 (str): Base64-encoded string of the receipt image.

    Returns:
        dict: Extracted receipt information with keys: date, amount, vendor, category.
    """
    prompt = f"""
You are an information extraction system.
Extract ONLY the following fields from the receipt image:

date: the receipt date as a string
amount: the total amount paid as it appears on the receipt
vendor: the merchant or vendor name
category: one of [{", ".join(CATEGORIES)}]

Return EXACTLY one JSON object with these four keys and NOTHING ELSE.
Do not include explanations, comments, or formatting.
Do not wrap the JSON in markdown.
If a field cannot be determined, use null.

The output must be valid JSON.
"""
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        seed=43,
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {
                        "type": "image_url",
                        "image_url": {"url": f"data:image/jpeg;base64,{image_b64}"}
                    }
                ]
            }
        ]
    )

    data = json.loads(response.choices[0].message.content)
    print("DEBUG raw model JSON:", data)
    return normalize_amount(data)
