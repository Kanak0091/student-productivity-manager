📌 Project OverviewThe Student Productivity & Task Management System is a unified, command-line Python application designed to help college students organize daily academic tasks, track study and project hours, and gain visual insights into their productivity habits.Built as a BCA Semester 1 Python Capstone Project, the system combines persistent CSV file handling, strict input validation, Pandas statistical summaries, and Matplotlib data visualizations into one seamless terminal workflow.✨ Key FeaturesModule / PhaseFeatureDescriptionPhase 1: DesignStructured SchemaOrganizes tasks with auto-incremented IDs, categories (Study, College, Personal), priority levels (High, Medium, Low), estimated hours, and status.Phase 2: StorageFull CRUD OperationsAdd new tasks, view all records, search by title/category keyword, mark tasks as Completed, and delete entries directly in tasks.csv.Phase 3: AnalyticsPandas SummaryAutomatically computes total tasks, completed vs. pending counts, overall completion percentage, and total logged hours.Phase 3: VisualsAutomated ChartsExports high-resolution PNG charts (category_chart.png and status_chart.png) comparing hours across categories and completion ratios.Phase 4: SafetyException HandlingProtects against empty titles, invalid categories/priorities, non-numeric or out-of-range hours (0.5–24), and file permission errors without crashing.📂 Repository Structurestudent-productivity-manager/
├── project.py           # Main unified application (Phases 1–4: CLI Menu, CRUD, Analytics & Validation)
├── tasks.csv            # Persistent CSV database pre-loaded with 30+ realistic student tasks
├── category_chart.png   # Generated bar chart of total study & work hours by category
├── status_chart.png     # Generated pie chart of task completion breakdown
├── Project_Report.pdf   # Complete capstone project report with screenshots and test results
└── README.md            # Project documentation and setup instructions
🗄️ Data Schema (tasks.csv)Every record in tasks.csv follows a clean 6-column structure:ColumnData TypeValidation / Allowed ValuesExampleidIntegerAuto-generated sequential ID (1, 2, 3...)1titleStringNon-empty task description (no commas)C Programming Loops PracticecategoryStringStudy, College, PersonalStudypriorityStringHigh, Medium, LowHighhoursFloatValid number between 0.5 and 24.02.0statusStringPending or CompletedCompleted🚀 Installation & How to Run1. PrerequisitesEnsure you have Python 3.8 or higher installed on your system.2. Clone the Repositorygit clone https://github.com/Kanak0091/student-productivity-manager.git
cd student-productivity-manager
3. Install Required Librariespip install pandas matplotlib
4. Run the Applicationpython project.py
🖥️ Interactive Menu GuideOnce launched, choose an option from 1 to 7:====================================
  STUDENT PRODUCTIVITY MANAGER      
====================================
1. Add New Task
2. View All Tasks
3. Search Task
4. Mark Task as Completed
5. Delete Task
6. View Analytics & Generate Charts
7. Exit
Enter your choice (1-7):
📊 Sample Analytics & Visual OutputsSelecting Option 6 analyzes tasks.csv using Pandas and generates two visual charts inside the project directory:Total Tasks Analyzed: 31 (22 Completed, 9 Pending)Overall Completion Rate: 71.0%Total Hours Logged: 57.0 hrs🧪 Testing & Exception HandlingThe application has been tested against valid, invalid, and boundary test cases:Empty Inputs: Rejects blank task titles or search keywords gracefully.Type Validation: Catches non-numeric hour entries (e.g., "abc") via try-except ValueError.Boundary Limits: Enforces estimated hours strictly within 0.5 to 24 hours.ID Verification: Prevents crashes when non-existent or non-numeric Task IDs are entered during updates or deletions.👨‍💻 AuthorKanak Sachin ChaudharyBCA – Semester 1 | Python Programming Capstone Project🔗 GitHub: @Kanak0091