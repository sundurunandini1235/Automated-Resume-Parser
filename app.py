import re

# Open and read the resume file
file = open("resumes/sample_resume.txt", "r")

content = file.read()

# Extract Name
lines = content.split("\n")
name = lines[0].replace("Name: ", "")

# Extract Email
email = re.findall(r'\S+@\S+', content)

# Extract Phone Number
phone = re.findall(r'\d{10}', content)

# Skills to search
skills_list = [
    "Python",
    "Java",
    "SQL",
    "HTML",
    "CSS",
    "JavaScript",
    "C",
    "C++",
    "Machine Learning",
    "Data Science",
    "Excel"
]

# Extract Skills
found_skills = []

for skill in skills_list:
    if skill.lower() in content.lower():
        found_skills.append(skill)

# Display Results
print("\n===== RESUME DETAILS =====")

print("Name :", name)

if email:
    print("Email :", email[0])
else:
    print("Email : Not Found")

if phone:
    print("Phone :", phone[0])
else:
    print("Phone : Not Found")

print("Skills :", ", ".join(found_skills))

file.close()-