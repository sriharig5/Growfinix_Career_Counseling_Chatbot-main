career_data = {

    "python": {
        "career": "Data Scientist",
        "salary": "8 LPA",
        "scope": "High Demand in AI Industry"
    },

    "machine learning": {
        "career": "ML Engineer",
        "salary": "12 LPA",
        "scope": "Very High Demand"
    },

    "web development": {
        "career": "Full Stack Developer",
        "salary": "6 LPA",
        "scope": "Growing IT Industry"
    },

    "design": {
        "career": "UI/UX Designer",
        "salary": "5 LPA",
        "scope": "Creative Industry"
    },

    "cyber security": {
        "career": "Cyber Security Analyst",
        "salary": "9 LPA",
        "scope": "Very High Demand"
    }
}

def recommend_career(skill):

    skill = skill.lower()

    if skill in career_data:
        return career_data[skill]

    return {
        "career": "Software Engineer",
        "salary": "5 LPA",
        "scope": "General IT Industry"
    }