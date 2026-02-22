import streamlit as st
import pandas as pd
from config import query_huggingface, get_snowflake_connection

st.set_page_config(page_title="AI Data Analyst", layout="wide")

st.title("🤖 AI Data Analyst (Hugging Face + Snowflake)")

# -------------------------------
# Generate SQL from Question
# -------------------------------
def generate_sql(question):

    prompt = f"""
    You are a Snowflake SQL expert.
    Convert the following natural language question into SQL query.
    Only return SQL. No explanation.

    Question: {question}
    """

    response = query_huggingface(prompt)

    return response


# -------------------------------
# Execute SQL in Snowflake
# -------------------------------
def run_query(sql_query):

    conn = get_snowflake_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(sql_query)
        df = pd.DataFrame(cursor.fetchall(), columns=[col[0] for col in cursor.description])
        return df
    finally:
        cursor.close()
        conn.close()


# -------------------------------
# Streamlit UI
# -------------------------------
question = st.text_input("💬 Ask your data question:")

if st.button("Generate Insights"):

    if not question:
        st.warning("Please enter a question.")
    else:
        try:
            st.subheader("🧠 Generated SQL")
            sql_query = generate_sql(question)
            st.code(sql_query, language="sql")

            st.subheader("📊 Query Results")
            df = run_query(sql_query)
            st.dataframe(df)

        except Exception as e:
            st.error(f"Error: {str(e)}")