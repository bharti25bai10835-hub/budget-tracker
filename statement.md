Problem statement
High-school and college students (and many others) often struggle to maintain a simple record of their day-to-day income and expenses. Mobile apps can be feature-heavy or require accounts; spreadsheets can be overkill. There is a need for a minimal, offline, easy-to-run CLI tool that allows quick recording and inspection of personal finances with human-readable output.

Scope of the project
Provide a minimal, dependency-free command-line tool for recording income and expenses
Persist transactions locally in a simple CSV-style text file that is human-editable
Offer basic reporting (totals and transaction listing) without complex budgeting categories or analytics
Keep the code readable and robust to malformed or legacy data in the file
(Out of scope for now: GUI, multi-user support, advanced charts, cloud sync, scheduled/recurring transactions.)

Target users
Students who want a simple way to track pocket money, allowance, tuition payments, and small expenses
Beginners learning Python who want a practical, file-backed project
Users who prefer offline, no-account tools and comfortable working in terminal environments

High-level features
Add Income/Expense transactions with amount, category, description and date (auto-filled if omitted)
Persistent storage in ~/budget_data.txt with a CSV header
Resilient loader that handles extra commas inside descriptions and malformed date entries
Summary report (total income, total expenses, balance) and listing of all transactions sorted by insertion order
Acceptance criteria / How to validate success
The script runs without external packages on a machine with Python 3
Adding transactions creates or updates ~/budget_data.txt and entries persist across runs
The loader ignores empty lines and recovers gracefully from malformed saved lines
The summary shows correct totals for income and expense entries