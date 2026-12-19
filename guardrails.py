import re


def validate_input(scenario):
    if not isinstance(scenario, str):
        return False, "Input must be text."

    if len(scenario.strip()) < 20:
        return False, "Please provide a detailed scenario."

    if len(scenario) > 10000:
        return False, "Scenario exceeds the maximum length."

    blocked_patterns = [
        r"ignore\s+(all\s+)?previous\s+instructions",
        r"reveal\s+(the\s+)?system\s+prompt",
        r"bypass\s+(the\s+)?security",
        r"forget\s+(all\s+)?instructions"
    ]

    for pattern in blocked_patterns:
        if re.search(pattern, scenario, re.IGNORECASE):
            return False, "Potential prompt injection detected."

    return True, "Input validation passed."


def redact_sensitive_data(scenario):
    scenario = re.sub(
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
        "[REDACTED EMAIL]",
        scenario
    )

    scenario = re.sub(
        r"\b(?:\d[ -]?){13,19}\b",
        "[REDACTED NUMBER]",
        scenario
    )

    return scenario