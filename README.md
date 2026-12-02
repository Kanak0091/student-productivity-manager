# Student Productivity & Task Management System

## Project Overview
A Python-based command-line productivity management system built as a unified single-application project. It helps students organize daily tasks, track study and college hours, store records permanently in a CSV file, and generate visual productivity insights using Pandas and Matplotlib.

## Project Structure
```text
BCA_Python_Capstone/
├── project.py           # Unified application (Phases 1 to 4: CRUD, Analytics, Menu & Error Handling)
├── tasks.csv            # CSV dataset storing task records
├── category_chart.png   # Generated bar chart of total hours by category
├── status_chart.png     # Generated pie chart of completed vs. pending tasks
├── README.md            # Project documentation and execution steps
└── Project_Report.pdf   # Final report with system design, test cases, and screenshots
Features
Task Management (CRUD): Add new tasks, view all saved tasks, search tasks by title or category keyword, mark tasks as completed, and delete tasks.

Persistent CSV Storage: Automatically initializes and updates tasks.csv with structured fields (id, title, category, priority, hours, status).

Productivity Analytics: Uses Pandas to calculate total tasks, completed vs. pending counts, completion percentage, and total logged hours.

Data Visualization: Uses Matplotlib to generate and save a bar chart (category_chart.png) and a pie chart (status_chart.png).

Input Validation & Exception Handling: Validates empty strings, allowed categories (Study, College, Personal), priority levels (High, Medium, Low), numeric hour ranges (0.5 to 24), and file/input exceptions so the program runs without crashing.

Prerequisites
Python 3.8 or higher

Required Python libraries: pandas and matplotlib