def get_industry_prompt(
    inputs,
    context
):

    return f"""
Industry:
{inputs['industry_name']}

Region:
{inputs['region']}

Context:
{context}

Generate:

# Industry Overview
# Market Size
# Key Players
# Opportunities
# Risks
# Porter's Five Forces
# Future Outlook
# Strategic Recommendations
# Executive Summary
"""