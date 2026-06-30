from normalizers.skills import normalize_skill

skills = [
    "python",
    "PYTHON",
    "Java",
    "java",
    "sql",
    "SQL",
    "js",
    "javascript"
]

for skill in skills:
    print(skill, "->", normalize_skill(skill))