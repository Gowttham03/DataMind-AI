
import re
from ollama import chat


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

    response = chat(
        model="qwen2.5-coder:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    sql = response.message.content.strip()

    sql = re.sub(r"`+", "", sql)
    sql = re.sub(r"^\s*sql\s*", "", sql, flags=re.IGNORECASE)

    return sql.strip()
