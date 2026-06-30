SKILL_MAPPING = {

    "python": "Python",

    "java": "Java",

    "sql": "SQL",

    "machine learning": "Machine Learning",

    "docker": "Docker",

    "git": "Git",

    "javascript": "JavaScript",

    "js": "JavaScript",

    "c++": "C++"
}


def normalize_skill(skill: str):

    skill = skill.strip().lower()

    return SKILL_MAPPING.get(skill, skill.title())