import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def load_data():
    try:
        data = pd.read_csv("student_performance.csv")
        data.columns = data.columns.str.strip()

        required_columns = ["Student", "Python", "Maths", "English"]

        for column in required_columns:
            if column not in data.columns:
                print("Missing column:", column)

                return None
        return data
    
    except FileNotFoundError:
        print("Error: Student CSV file not found!")
        return None


def clean_data(data):
    data = data.drop_duplicates()

    subjects = ["Python", "Maths", "English"]
    for subject in subjects:
        data[subject] = pd.to_numeric(
            data[subject], errors ="coerce"
        )
    data[subject] = data[subject].where(
        data[subject].between(0, 100)
)
    print(data.isnull().sum())
    data = data.dropna(subset=subjects)

    return data
def analyze_data(data):
    subjects = ["Python", "Maths", "English"]

    #calculate average marks of each student
    data["Average"] = data[subjects].mean(axis=1)

    #round averages to 2 decimal places
    data['Average'] = data["Average"].round(2)

    #function to assign grades
    def calculate_grade(average):
        if average >=90:
            return "A+"
        if average >=80:
            return "A"
        if average >=70:
            return "B"
        if average >=60:
            return "C"
        if average >=50:
            return "D"
        else:
            return "F"

    #apply grades to all students 
    data["grade"] =data["Average"].apply(calculate_grade)
    return data


def show_insights(data):
    
    subjects =["Python", "Maths", "English"]
    # Calculate subject-wise averages
    subject_averages = data[subjects].mean()

    # Calculate class average
    class_average = data["Average"].mean()

    # Find topper
    topper = data.loc[data["Average"].idxmax()]

    # Find lowest performer
    lowest = data.loc[data["Average"].idxmin()]

    # Find best and weakest subjects
    best_subject = subject_averages.idxmax()
    weakest_subject = subject_averages.idxmin()

    # Count grades
    grade_distribution = data["grade"].value_counts()

    print("\n----- PERFORMANCE INSIGHTS -----")

    print("\nSubject-wise averages:")
    print(subject_averages.round(2))

    print("\nClass average:", round(class_average, 2))

    print("\nTop performer:")
    print(topper[["Student", "Average", "grade"]])

    print("\nLowest performer:")
    print(lowest[["Student", "Average", "grade"]])

    print("\nBest subject:", best_subject)
    print("Weakest subject:", weakest_subject)

    print("\nGrade distribution:")
    print(grade_distribution)

    standard_deviation = np.std(data["Average"])
    print("\nStandard deviation:", round(standard_deviation, 2))

def create_charts(data):
    plt.figure(figsize=(8,5))

    plt.bar(data["Student"], data["Average"]) 

    plt.title("Student Average Performance")
    plt.xlabel("Students")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)
    plt.show()

def subject_chart(data):
    subjects = ["Python", "Maths", "English"]

    subject_averages = data[subjects].mean()

    plt.figure(figsize=(8, 5))

    plt.bar(subject_averages.index, subject_averages.values)

    plt.title("Subject-wise Average Performance")
    plt.xlabel("Subjects")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)

    plt.show()
    
def grade_chart(data):
    grade_counts = data["grade"].value_counts()

    plt.figure(figsize=(7, 7))

    plt.pie(
        grade_counts.values,
        labels=grade_counts.index,
        autopct="%1.1f%%"
    )

    plt.title("Grade Distribution")

    plt.show()


def generate_report(data):
    
    class_average =data["Average"].mean()

    topper = data.loc[data["Average"].idxmax()]
    subjects = ["Python", "Maths", "English"]
    subject_averages = data[subjects].mean()

    best_subject = subject_averages.idxmax()
    weakest_subject = subject_averages.idxmin()

    print("\n========== FINAL REPORT ==========")

    print("Total students:", len(data))

    print("Class average:", round(class_average, 2))

    print("Topper:", topper["Student"])

    print("Topper's average:", topper["Average"])

    print("Best performing subject:", best_subject)

    print("Weakest performing subject:", weakest_subject)

    print("\n==================================")

def export_report(data):
    os.makedirs("reports", exist_ok=True)
    data.to_csv("reports/student_report.csv", index=False)
    print("\nReport saved successfully!")
    
def main():
    data = load_data()

    if data is None:
        return
    data = clean_data(data)

    if data.empty:
        print("Error: No valid student records found!")
        return
    data = analyze_data(data)
    

    print("STUDENT PERFORMANCE ANALYSIS")
    print(data)

    show_insights(data)
    create_charts(data)
    subject_chart(data)
    grade_chart(data)

    generate_report(data)
    export_report(data)


    
if __name__ == "__main__":
    main()
