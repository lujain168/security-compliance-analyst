import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def get_requirements() -> list:
    with open(BASE_DIR / "knowledge_base.json",
              "r", encoding="utf-8") as file:
        return json.load(file)


def get_requirement(requirement_id: str) -> dict:
    requirements = get_requirements()

    for requirement in requirements:
        if requirement["id"] == requirement_id:
            return requirement

    return {"error": "Requirement not found"}


def calculate_risk(likelihood: int, impact: int) -> dict:    
    if likelihood not in range(1, 6) or impact not in range(1, 6):
        return {"error": "Values must be between 1 and 5"}

    score = likelihood * impact

    if score >= 20:
        level = "Critical"
    elif score >= 12:
        level = "High"
    elif score >= 5:
        level = "Medium"
    else:
        level = "Low"

    return {
        "score": score,
        "level": level
    }