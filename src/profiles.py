from typing import Dict, List


BASE = {
    "keywords": [
        "cross-functional",
        "ownership",
        "impact",
        "collaboration",
        "quality",
        "delivery",
    ]
}


FRONTEND = {
    "keywords": [
        "React",
        "TypeScript",
        "Accessibility",
        "Performance",
        "CSS",
        "Testing",
    ]
}


BACKEND = {
    "keywords": [
        "Python",
        "Go",
        "PostgreSQL",
        "API",
        "Scalability",
        "Observability",
    ]
}


DATA = {
    "keywords": [
        "SQL",
        "ETL",
        "Experimentation",
        "Dashboards",
        "Statistics",
        "Python",
    ]
}


PRODUCT = {
    "keywords": [
        "Roadmapping",
        "Stakeholders",
        "KPIs",
        "Discovery",
        "Prioritization",
        "Delivery",
    ]
}


def merge_keywords(*profiles: Dict[str, List[str]]):
    merged = set()
    for p in profiles:
        merged.update(p.get("keywords", []))
    return {"keywords": list(merged)}


def load_profile(name: str) -> Dict[str, List[str]]:
    name = (name or "").strip().lower()
    if name in ("frontend", "fe"):
        specific = FRONTEND
    elif name in ("backend", "be"):
        specific = BACKEND
    elif name in ("data", "ds"):
        specific = DATA
    elif name in ("product", "pm"):
        specific = PRODUCT
    else:
        specific = {}
    return merge_keywords(BASE, specific)

