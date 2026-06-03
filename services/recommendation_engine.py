def generate_recommendation_prompt(
    company,
    industry,
    report_text
):

    return f"""
You are a senior partner at McKinsey.

Company:
{company}

Industry:
{industry}

Analysis:
{report_text}

Generate:

# Top 3 Strategic Priorities

For each:

1. Initiative
2. Expected Impact
3. Difficulty
4. Timeline

Use consulting language.

Return in table format.
"""