skills = [

    "python",
    "sql",
    "java",
    "html",
    "css",
    "javascript",
    "mysql",
    "mongodb",
    "git",
    "flask",
    "django",
    "machine learning",
    "tensorflow",
    "keras",
    "numpy",
    "pandas",
    "power bi",
    "tableau",
    "aws",
    "docker"

]

def extract_skills(text):

    text = text.lower()

    found = []

    for skill in skills:

        if skill in text:

            found.append(skill)

    return found