def convert_metric_to_score(value):

    value = value.lower()

    if "very high" in value:
        return 100

    elif "high" in value:
        return 75

    elif "medium" in value:
        return 50

    elif "low" in value:
        return 25

    return 0