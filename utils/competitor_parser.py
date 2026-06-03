import pandas as pd

def generate_competitor_table():

    data = {
        "Metric": [
            "Innovation",
            "Market Presence",
            "Pricing Power",
            "Growth Potential"
        ],
        "Company": [
            "High",
            "High",
            "High",
            "Medium"
        ],
        "Competitor 1": [
            "Medium",
            "High",
            "Medium",
            "High"
        ],
        "Competitor 2": [
            "High",
            "Medium",
            "Low",
            "Medium"
        ]
    }

    return pd.DataFrame(data)