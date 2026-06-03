def get_comparison_prompt(inputs):

    return f"""
Compare:

{inputs['company_a']}

vs

{inputs['company_b']}

Industry:
{inputs['industry']}

Region:
{inputs['region']}

Generate:

# Executive Summary
# Business Model Comparison
# Strength Comparison
# Weakness Comparison
# Growth Potential
# Risks
# Recommendation
"""