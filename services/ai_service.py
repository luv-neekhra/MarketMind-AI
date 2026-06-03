
import os
import google.generativeai as genai

from services.search_service import get_company_news

from prompts.company_prompt import get_company_prompt
from prompts.comparison_prompt import get_comparison_prompt
from prompts.industry_prompt import get_industry_prompt
from prompts.scenario_prompt import get_scenario_prompt

genai.configure(
    api_key=os.getenv("GOOGLE_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)

def build_context(search_results):

    organic = search_results.get(
        "organic",
        []
    )

    context = ""

    for result in organic[:5]:

        context += f"""
Title: {result.get('title')}
Snippet: {result.get('snippet')}
"""

    return context, organic


def generate_report(
    analysis_type,
    framework,
    inputs
):

    market_data = []

    if analysis_type == "Single Company":

        results = get_company_news(
            inputs["company"]
        )

        context, market_data = build_context(
            results
        )

        prompt = get_company_prompt(
            inputs,
            context,
            framework
        )

    elif analysis_type == "Company Comparison":

        prompt = get_comparison_prompt(
            inputs
        )

    elif analysis_type == "Industry Analysis":

        results = get_company_news(
            inputs["industry_name"]
        )

        context, market_data = build_context(
            results
        )

        prompt = get_industry_prompt(
            inputs,
            context
        )

    else:

        prompt = get_scenario_prompt(
            inputs
        )

    response = model.generate_content(
        prompt
    )

    return (
        response.text,
        market_data
    )

