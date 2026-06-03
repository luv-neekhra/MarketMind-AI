def get_scenario_prompt(
    inputs
):

    return f"""
Company:
{inputs['company']}

Scenario:
{inputs['scenario']}

Generate:

# Situation Overview
# Strategic Objective
# Opportunities
# Risks
# Competitor Reactions
# Required Resources
# Implementation Roadmap
# Success Probability
# Executive Recommendation
"""