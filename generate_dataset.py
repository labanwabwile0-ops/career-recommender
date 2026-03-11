import pandas as pd
import random

# Career-specific feature pools
career_feature_map = {
    "Software Developer": {
        "field": "Technology",
        "subjects": ["Math","Computer Studies","Physics"],
        "industries": ["IT","Startups"],
        "traits": ["Analytical","Creative"]
    },
    "Web Developer": {
        "field": "Technology",
        "subjects": ["Computer Studies","Math","Art"],
        "industries": ["IT","Media","Startups"],
        "traits": ["Creative","Organized"]
    },
    "Network Technician": {
        "field": "Technology",
        "subjects": ["Physics","Computer Studies"],
        "industries": ["IT","Corporate"],
        "traits": ["Organized","Analytical"]
    },
    "Data Analyst": {
        "field": "Technology",
        "subjects": ["Math","Statistics","Economics"],
        "industries": ["Finance","IT"],
        "traits": ["Analytical","Organized"]
    },
    "Cybersecurity Analyst": {
        "field": "Technology",
        "subjects": ["Computer Studies","Math"],
        "industries": ["IT","Corporate"],
        "traits": ["Analytical","Organized"]
    },
    "Accountant": {
        "field": "Business",
        "subjects": ["Math","Economics"],
        "industries": ["Finance","Corporate"],
        "traits": ["Organized","Analytical"]
    },
    "Financial Analyst": {
        "field": "Business",
        "subjects": ["Economics","Math"],
        "industries": ["Finance","Corporate"],
        "traits": ["Analytical","Organized"]
    },
    "Entrepreneur": {
        "field": "Business",
        "subjects": ["Business Studies","Economics","English"],
        "industries": ["Startups","Corporate"],
        "traits": ["Creative","Leadership"]
    },
    "Marketing Officer": {
        "field": "Business",
        "subjects": ["English","Business Studies"],
        "industries": ["Media","Corporate"],
        "traits": ["Creative","Empathetic"]
    },
    "Human Resource Officer": {
        "field": "Business",
        "subjects": ["English","Business Studies"],
        "industries": ["Corporate"],
        "traits": ["Empathetic","Organized"]
    },
    "Teacher": {
        "field": "Education",
        "subjects": ["English","Biology","Math"],
        "industries": ["Education"],
        "traits": ["Empathetic","Organized"]
    },
    "Lecturer": {
        "field": "Education",
        "subjects": ["Subject Based","Math","English"],
        "industries": ["Education"],
        "traits": ["Analytical","Organized"]
    },
    "Education Administrator": {
        "field": "Education",
        "subjects": ["English","Business Studies"],
        "industries": ["Education","Corporate"],
        "traits": ["Organized","Leadership"]
    },
    "Nurse": {
        "field": "Health",
        "subjects": ["Biology","Chemistry"],
        "industries": ["Healthcare"],
        "traits": ["Empathetic","Organized"]
    },
    "Clinical Officer": {
        "field": "Health",
        "subjects": ["Biology","Chemistry"],
        "industries": ["Healthcare"],
        "traits": ["Analytical","Empathetic"]
    },
    "Public Health Officer": {
        "field": "Health",
        "subjects": ["Biology","Chemistry"],
        "industries": ["Healthcare"],
        "traits": ["Organized","Leadership"]
    },
    "Journalist": {
        "field": "Creative",
        "subjects": ["English","Art"],
        "industries": ["Media"],
        "traits": ["Creative","Organized"]
    },
    "Graphic Designer": {
        "field": "Creative",
        "subjects": ["Art","Computer Studies"],
        "industries": ["Media","Startups"],
        "traits": ["Creative","Analytical"]
    },
    "Content Creator": {
        "field": "Creative",
        "subjects": ["English","Art"],
        "industries": ["Media","Startups"],
        "traits": ["Creative","Organized"]
    },
    "Film Editor": {
        "field": "Creative",
        "subjects": ["Art","English"],
        "industries": ["Media"],
        "traits": ["Creative","Analytical"]
    }
}

# Shared pools
skill_levels = ["Beginner","Intermediate","Advanced"]
work_styles = ["Independent","Team-oriented","Leadership","Research-focused"]
career_goals = ["High income","Social impact","Innovation","Stability"]
clubs = ["Coding Club","Debate Club","Drama Club","Volunteering","Art Club","Film Club","Medical Club","Entrepreneurship Club","Electronics Club","Statistics Club","Investment Club","Student Council","Writing Club","Hacking Club"]
locations = ["Urban","Rural","Remote","International"]

# Generate dataset
rows = []
career_id = 1
for career_name, features in career_feature_map.items():
    for i in range(50):  # 50 rows per career = 1000 total
        row = [
            career_id,
            career_name,
            features["field"],
            random.choice(features["subjects"]),
            features["field"],  # interest_area matches field
            random.choice(skill_levels),
            random.choice(work_styles),
            random.choice(career_goals),
            random.choice(features["industries"]),
            random.choice(features["traits"]),
            random.choice(clubs),
            random.choice(locations)
        ]
        rows.append(row)
        career_id += 1

# Create DataFrame
df = pd.DataFrame(rows, columns=[
    "career_id","career_name","field","favorite_subject","interest_area",
    "skill_level","work_style","career_goal","preferred_industry",
    "personality_trait","extracurriculars","location_preference"
])

# Save to CSV
df.to_csv("career.csv", index=False)
print("Structured dataset generated: career.csv with", len(df), "rows")
