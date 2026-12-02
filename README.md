<div align="center">
  <img src="header_banner.png" width="100%" alt="Student Productivity Manager Header"/>
</div>

<br/>

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualizations-11557c?style=for-the-badge&logo=plotly&logoColor=white)](https://matplotlib.org/)
[![Storage](https://img.shields.io/badge/Storage-CSV%20Database-2ea44f?style=for-the-badge&logo=files&logoColor=white)](#)
[![Course](https://img.shields.io/badge/BCA-Semester%201%20Capstone-ff6b6b?style=for-the-badge)](#)

</div>

---

## 📌 Project Overview

**Student Productivity & Task Management System** is a unified, command-line Python application built to help students organize daily academic assignments, lab work, exam preparation, and personal routines in one place.

Designed as a single integrated application (`project.py`), it combines persistent CSV file storage with **Pandas** data analytics and **Matplotlib** chart generation to turn everyday task logs into clear productivity insights.

---

## ✨ Key Features

- **Complete Task Management (CRUD):** Add new tasks with auto-incremented IDs, view all saved tasks, search by title or category keyword, mark tasks as `Completed`, and delete outdated tasks.
- **Persistent CSV Storage:** Automatically initializes and updates `tasks.csv` so all task records stay saved across sessions.
- **Automated Productivity Analytics:** Uses **Pandas** to calculate total tasks, completed vs. pending counts, overall completion rate (`%`), and total logged hours.
- **Visual Data Insights:** Uses **Matplotlib** to generate and export a bar chart (`category_chart.png`) comparing hours spent across categories and a pie chart (`status_chart.png`) displaying task completion ratios.
- **Input Validation & Exception Handling:** Validates empty titles, allowed categories/priorities, numeric hour ranges (`0.5` to `24.0`), missing task IDs, and file errors so the program runs without crashing.

---

## 📂 Repository Structure

- **`project.py`** — Unified CLI application (Phases 1–4: Design, CRUD, Analytics & Error Handling)
- **`tasks.csv`** — CSV database pre-populated with 31 sample student task records
- **`category_chart.png`** — Generated bar chart of total study & work hours by category
- **`status_chart.png`** — Generated pie chart of completed vs. pending tasks
- **`header_banner.png` & `footer_banner.png`** — Custom repository banners
- **`README.md`** — Project documentation and execution steps

---

## 🗄️ Data Schema (`tasks.csv`)

Each row in `tasks.csv` stores 6 structured fields:

| Field | Data Type | Allowed Values / Validation Rules | Example |
| :--- | :--- | :--- | :--- |
| **`id`** | Integer | Auto-generated sequential ID (`1, 2, 3...`) | `1` |
| **`title`** | String | Non-empty task description (no commas) | `Python Viva Prep` |
| **`category`** | String | `Study`, `College`, or `Personal` | `Study` |
| **`priority`** | String | `High`, `Medium`, or `Low` | `High` |
| **`hours`** | Float | Estimated duration between `0.5` and `24.0` hrs | `2.0` |
| **`status`** | String | `Pending` (default) or `Completed` | `Completed` |

---

## 🚀 Installation & How to Run

1. **Clone the repository:** `git clone [https://github.com/Kanak0091/student-productivity-manager.git](https://github.com/Kanak0091/student-productivity-manager.git)`
2. **Open the project folder:** `cd student-productivity-manager`
3. **Install required libraries:** `pip install pandas matplotlib`
4. **Run the application:** `python project.py`

---

## 🖥️ Application Menu Options

When you run `python project.py`, select from the interactive menu (`1` to `7`):

| Option | Action | Description |
| :---: | :--- | :--- |
| **`1`** | **Add New Task** | Prompts for title, category, priority, and hours; saves to `tasks.csv`. |
| **`2`** | **View All Tasks** | Displays every saved task with its ID, category, priority, hours, and status. |
| **`3`** | **Search Task** | Filters tasks matching a keyword in the task title or category. |
| **`4`** | **Mark Task as Completed** | Updates the selected task's status from `Pending` to `Completed`. |
| **`5`** | **Delete Task** | Removes a task permanently from `tasks.csv` by its Task ID. |
| **`6`** | **View Analytics & Charts** | Prints Pandas summary metrics and saves `category_chart.png` & `status_chart.png`. |
| **`7`** | **Exit** | Safely closes the application. |

---

## 📊 Sample Analytics & Visual Outputs

Running **Option 6** on the included 31-task dataset (`57.0` total logged hours, `71.0%` completion rate) generates the following charts directly in the project folder:

<div align="center">
  <table>
    <tr>
      <td align="center"><b>Hours Spent by Category</b></td>
      <td align="center"><b>Task Completion Breakdown</b></td>
    </tr>
    <tr>
      <td><img src="category_chart.png" width="400" alt="Category Bar Chart"/></td>
      <td><img src="status_chart.png" width="400" alt="Status Pie Chart"/></td>
    </tr>
  </table>
</div>

---

## 🧪 Testing & Exception Handling Summary

| Test ID | Test Case | Input Given | Expected & Observed Outcome | Status |
| :--- | :--- | :--- | :--- | :---: |
| **TC-01** | Valid Task Entry | `"Python Viva Prep"`, `Study`, `High`, `2.0` | Saved to `tasks.csv` with auto-assigned ID | ✅ Pass |
| **TC-02** | Invalid Hour Type | `"abc"` for estimated hours | Caught by `ValueError`; clean error printed | ✅ Pass |
| **TC-03** | Boundary Check | `0` or `30` for estimated hours | Rejected; enforces `0.5` to `24` hours limit | ✅ Pass |
| **TC-04** | Invalid Task ID | `"xyz"` or `999` in Complete/Delete | Handled gracefully without crashing | ✅ Pass |
| **TC-05** | Invalid Menu Choice | `9` at main menu prompt | Prompts user to enter a number from `1` to `7` | ✅ Pass |

---

## 👨‍💻 Author

**Kanak Sachin Chaudhary**  
*BCA — Semester 1 | Python Programming Capstone Project*  
🔗 GitHub: [@Kanak0091](https://github.com/Kanak0091)

<br/>

<div align="center">
  <img src="footer_banner.png" width="100%" alt="Student Productivity Manager Footer"/>
</div>