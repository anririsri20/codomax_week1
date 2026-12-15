
# Student Performance Analysis

A Python application developed as part of my Week 1 Data Science Internship at Codomax Digital Solutions.

The application analyzes student academic performance using Pandas, NumPy, and Matplotlib. It cleans and validates student data, calculates averages, assigns grades, generates visual insights, and exports analyzed data.

## Features

- **Data Cleaning:** Handles missing values, duplicate records, and non-numeric marks.
- **Data Validation:** Ensures marks are within the valid range of 0–100.
- **Average Calculation:** Calculates individual student averages, subject-wise averages, and the overall class average.
- **Grade Assignment:** Assigns grades (A+, A, B, C, D, F) based on average marks.
- **Performance Insights:** Identifies the top performer, lowest performer, best subject, and weakest subject.
- **Statistical Analysis:** Calculates standard deviation using NumPy.
- **Grade Distribution:** Counts students in each grade category.
- **Data Visualization:** Generates three charts using Matplotlib.
- **Error Handling:** Handles missing CSV files, missing columns, and datasets with no valid student records.
- **Report Generation:** Displays a final performance summary in the terminal.
- **Report Export:** Automatically creates a reports directory and exports analyzed student data into a CSV file.

## Technologies Used

- Python 3.x
- Pandas
- NumPy
- Matplotlib
- OS Module

## Project Structure

```text
codomax_week1/
│
├── main.py
├── student_performance.csv
├── requirements.txt
├── README.md
└── reports/
    └── student_report.csv
```

The reports directory and output CSV are generated automatically when the application runs.

## Installation

1. Clone the repository:

```bash
git clone https://github.com/anririsri20/codomax_week1.git
```

2. Navigate to the project folder:

```bash
cd codomax_week1
```

3. Install the required libraries:

```bash
pip install -r requirements.txt
```

## Usage

Run the application using:

```bash
python main.py
```

The application will:

1. Load the student dataset.
2. Clean and validate student records.
3. Calculate averages and assign grades.
4. Generate statistical and performance insights.
5. Display performance charts.
6. Print the final performance report.
7. Export analyzed data to `reports/student_report.csv`.

## Data Visualizations

The application generates the following charts:

- Student Average Performance — Bar Chart
- Subject-wise Average Performance — Bar Chart
- Grade Distribution — Pie Chart

## Grading Scale

| Average Marks | Grade |
|---|---|
| 90 and above | A+ |
| 80–89.99 | A |
| 70–79.99 | B |
| 60–69.99 | C |
| 50–59.99 | D |
| Below 50 | F |

## Learning Outcomes

Through this project, I gained practical experience in:

- Data cleaning and preprocessing
- Exploratory data analysis
- Statistical analysis using NumPy
- Data visualization using Matplotlib
- Exception handling and data validation
- Modular Python programming
- Automated report generation

## Author

**RANGOLI NIDHIRAJ**

Data Science Intern at Codomax Digital Solutions

[GitHub Profile](https://github.com/anririsri20)
