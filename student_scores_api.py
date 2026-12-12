
import requests
import matplotlib.pyplot as plt

# Step 1: API URL
url = "https://api.slingacademy.com/v1/sample-data/files/student-scores.json"

try:
    # Step 2: Fetch student data
    response = requests.get(url, timeout=20)
    response.raise_for_status()

    students = response.json()

    print("API connected successfully!")
    print("Total students:", len(students))

    # Step 3: Store subject names
    subjects = [
        "math_score",
        "history_score",
        "physics_score",
        "chemistry_score",
        "biology_score",
        "english_score",
        "geography_score"
    ]

    # Step 4: Calculate each student's average
    student_names = []
    student_averages = []
    all_scores = []

    for student in students:

        name = student["first_name"] + " " + student["last_name"]

        scores = [student[subject] for subject in subjects]

        average = sum(scores) / len(scores)

        student_names.append(name)
        student_averages.append(average)

        all_scores.extend(scores)

    # Step 5: Calculate overall average
    overall_average = sum(all_scores) / len(all_scores)

    print("\nFirst 5 students' averages:")

    for name, average in zip(student_names[:5],
                             student_averages[:5]):
        print(name, ":", round(average, 2))

    print("\nOverall Average Score:",
          round(overall_average, 2))

    # Step 6: Create bar chart for first 10 students
    plt.figure(figsize=(12, 6))

    plt.bar(student_names[:10], student_averages[:10])

    plt.xlabel("Students")
    plt.ylabel("Average Marks")
    plt.title("Average Test Scores of First 10 Students")

    plt.xticks(rotation=45)
    plt.tight_layout()

    # Step 7: Display chart
    plt.show()

except requests.exceptions.RequestException as error:
    print("API request failed:", error)

except (KeyError, TypeError, ValueError) as error:
    print("Data processing error:", error)
