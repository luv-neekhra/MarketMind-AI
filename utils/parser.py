import re

def extract_metrics(report):

    metrics = {
        "growth": "N/A",
        "competition": "N/A",
        "risk": "N/A",
        "investment": "N/A"
    }

    patterns = {
        "growth":
        r"Market Growth Potential:\s*(.*)",

        "competition":
        r"Competitive Intensity:\s*(.*)",

        "risk":
        r"Business Risk:\s*(.*)",

        "investment":
        r"Investment Attractiveness:\s*(.*)"
    }

    for key, pattern in patterns.items():

        match = re.search(
            pattern,
            report,
            re.IGNORECASE
        )

        if match:
            value = match.group(1).strip()

            value = value.replace("**", "")
            value = value.replace("*", "")

            metrics[key] = value

    return metrics

def extract_score(report):

    match = re.search(
        r"Strategic Score:\s*(\d+)",
        report
    )

    if match:
        return int(match.group(1))

    return None