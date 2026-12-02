class ProgressionEngine:
    def __init__(self):
        self.my_skills = {
            "python": 5,
            "fastapi": 4,
            "sqlalchemy": 4,
            "pydantic": 4,
            "sqlite": 4,
            "docker": 1,
            "aws lambda": 0,
            "selenium": 2,
            "django": 3,
            "flask": 3,
            "jwt": 3,
        }

    def calculate_score(self, lead_tech_stack: list[str]) -> int:
        if not lead_tech_stack:
            return 0

        score_total = sum(self.my_skills.get(tech.lower(), 0) for tech in lead_tech_stack)
        score = (score_total + len(lead_tech_stack) // 2) // len(lead_tech_stack)
        return min(5, max(0, score))
