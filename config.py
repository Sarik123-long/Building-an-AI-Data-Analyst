import os
import requests
import snowflake.connector
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Validate required variables
required_vars = [
    "HUGGINGFACE_API_KEY",
    "SNOWFLAKE_USER",
    "SNOWFLAKE_PASSWORD",
    "SNOWFLAKE_ACCOUNT",
    "SNOWFLAKE_WAREHOUSE",
    "SNOWFLAKE_DATABASE",
    "SNOWFLAKE_SCHEMA"
]

for var in required_vars:
    if not os.getenv(var):
        raise ValueError(f"❌ Missing environment variable: {var}")

HF_API_KEY = os.getenv("HUGGINGFACE_API_KEY")


# ---------------------------------
# Hugging Face Router API (2026)
# ---------------------------------
def query_huggingface(prompt):

    API_URL = "https://router.huggingface.co/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {HF_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "mistralai/Mistral-7B-Instruct-v0.2",
        "messages": [
            {"role": "system", "content": "You are a Snowflake SQL expert. Only return SQL query."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.2,
        "max_tokens": 300
    }

    response = requests.post(API_URL, headers=headers, json=payload)

    if response.status_code != 200:
        raise RuntimeError(f"❌ Hugging Face Error: {response.text}")

    result = response.json()

    return result["choices"][0]["message"]["content"]


# ---------------------------------
# Snowflake Connection
# ---------------------------------
def get_snowflake_connection():

    return snowflake.connector.connect(
        user=os.getenv("SNOWFLAKE_USER"),
        password=os.getenv("SNOWFLAKE_PASSWORD"),
        account=os.getenv("SNOWFLAKE_ACCOUNT"),
        warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
        database=os.getenv("SNOWFLAKE_DATABASE"),
        schema=os.getenv("SNOWFLAKE_SCHEMA")
    )