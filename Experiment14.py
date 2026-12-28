# Experiment 14: Write a Python program for a University Course Advisory system that recommends elective courses based on student interests.

courses = {
    "AI": ["Artificial Intelligence", "Machine Learning", "Deep Learning"],
    "Programming": ["Python Programming", "Java Programming", "Data Structures"],
    "Web Development": ["Web Technology", "Full Stack Development"],
    "Data Science": ["Data Science", "Data Analytics", "Big Data"],
    "Cloud": ["Cloud Computing", "AWS Fundamentals"]
}

print("University Course Advisory System")
print("Available Interests:", list(courses.keys()))

interest = input("Enter your interest: ").strip().title()

if interest in courses:
    print("\nRecommended Courses:")
    for course in courses[interest]:
        print("-", course)
else:
    print("No courses found for this interest.")