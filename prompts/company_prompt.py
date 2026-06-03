def get_company_prompt(
    inputs,
    context,
    framework
):

    if framework == "Porter's Five Forces":

        return f"""
Company: {inputs['company']}
Industry: {inputs['industry']}
Region: {inputs['region']}

Context:
{context}

Generate:

# Industry Overview
# Porter's Five Forces
# Strategic Implications
# Recommendations
# Executive Summary

METRICS:
Market Growth Potential:
Competitive Intensity:
Business Risk:
Investment Attractiveness:

Strategic Score: X/100
"""

    return f"""
Company: {inputs['company']}
Industry: {inputs['industry']}
Region: {inputs['region']}

Context:
{context}

Generate:

# Company Overview
# SWOT Analysis
# Competitor Analysis
# Market Trends
# Strategic Recommendations
# Executive Summary

METRICS:
Market Growth Potential:
Competitive Intensity:
Business Risk:
Investment Attractiveness:

Strategic Score: X/100
"""