Expense Tracker Dashboard
Overview

The Expense Tracker Dashboard is a web-based application built using Python and Flask that helps users manage and visualize their personal expenses. Users can add, view, and delete expenses while seeing a clear breakdown of spending by category and month. The application displays amounts in Indian Rupees (₹) and features interactive charts for better expense tracking.

Features

Add, view, and delete expenses

Track expenses by category (with pie chart visualization)

Monitor monthly spending trends (bar chart visualization)

Displays total expenses in Indian Rupees (₹)

User-friendly and responsive web interface

Technologies & Tools Used

Programming Language: Python 3

Web Framework: Flask

Database: SQLite

ORM: Flask-SQLAlchemy

Frontend: HTML, CSS, JavaScript

Charting Library: Chart.js

Development Tools: VS Code / PyCharm / Any text editor, Web browser

Installation & Setup
1. Clone the repository
git clone https://github.com/ameesha25bai10575/Expense-Tracker-web-application.githttps://github.com/ameesha25bai10575/Expense-Tracker-web-application.git
cd expense_tracker

2. Install dependencies

Ensure you have Python installed (Python 3.x recommended). Then run:

pip install -r requirements.txt

3. Run the application
python app.py

4. Open in browser

Navigate to:

http://127.0.0.1:5000/

Instructions for Testing

Open the application in your browser.

Click "Add New Expense" to add a new expense. Provide:

Title

Amount (in ₹)

Category

View the list of expenses on the homepage.

Delete any expense using the "Delete" button.

Observe the category-wise pie chart and monthly bar chart updating automatically.

All changes are stored in a local SQLite database (expenses.db).

Home Page

Add Expense Page

Charts

Notes

Ensure your browser supports JavaScript to render the charts.

You can customize the chart colors and styles in index.html andstyles.css.
