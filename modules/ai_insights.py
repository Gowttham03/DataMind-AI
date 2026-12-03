
from ollama import chat


def generate_insights(question, query_result):

    # Convert SQL results into readable text
    if query_result.empty:
        return """
### No Results Found

The query did not return any records.

Try asking a different question about your dataset.
"""

    result_data = query_result.to_string(
        index=False,
        max_rows=30
    )

    prompt = f"""
You are DataMind AI, a professional business data analyst.

USER QUESTION:
{question}

ACTUAL SQL QUERY RESULTS:
{result_data}

Analyse the results and create a business insights report.

Use this exact structure:

### 1. Executive Summary
Explain the result in simple English.

### 2. Key Findings
Identify the important patterns and numbers visible in the results.

### 3. Business Interpretation
Explain what these findings could mean for a business.

### 4. Recommendations
Suggest practical actions based only on the available evidence.

IMPORTANT RULES:
1. Use only the supplied query results.
2. Never invent numbers or statistics.
3. Do not assume information that is not available.
4. If the results are insufficient, clearly mention the limitation.
5. Keep the explanation concise and professional.
6. Do not generate SQL.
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

    return response.message.content.strip()
