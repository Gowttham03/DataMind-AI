
import re
import os
from google import genai


def generate_sql(question, columns):

    column_names = ", ".join(columns)

    prompt = f"""
    You are an expert SQLite SQL assistant.

    Database table: uploaded_data

    Available columns: {column_names}

    User question: {question}

    Rules:
    1. Generate only SQLite SELECT queries.
    2. Use only the available columns.
    3. Do not generate INSERT, UPDATE, DELETE or DROP.
    4. Return only the SQL query.
    5. Do not use Markdown code blocks.

    SQL Query:
    """

    api_key = os.getenv("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    sql = response.text.strip()

    sql = re.sub(r"`+", "", sql)
    sql = re.sub(r"^\s*sql\s*", "", sql, flags=re.IGNORECASE)

    return sql.strip()
