from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from collections import defaultdict

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///expenses.db"
app.config["SECRET_KEY"] = "secret123"
db = SQLAlchemy(app)

class Expense(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(100))
    date = db.Column(db.DateTime, default=datetime.utcnow)

@app.route("/")
def index():
    expenses = Expense.query.order_by(Expense.date.desc()).all()
    total = sum(exp.amount for exp in expenses)

    # Pie chart data (category-wise)
    categories = {}
    for exp in expenses:
        categories[exp.category] = categories.get(exp.category, 0) + exp.amount
    chart_labels = list(categories.keys())
    chart_values = list(categories.values())

    # Bar chart data (monthly expenses)
    monthly_totals = defaultdict(float)
    for exp in expenses:
        month = exp.date.strftime("%Y-%m")  # Format: YYYY-MM
        monthly_totals[month] += exp.amount
    months = sorted(monthly_totals.keys())
    monthly_values = [monthly_totals[m] for m in months]

    return render_template("index.html", expenses=expenses, total=total,
                           chart_labels=chart_labels, chart_values=chart_values,
                           months=months, monthly_values=monthly_values)

@app.route("/add", methods=["GET", "POST"])
def add_expense():
    if request.method == "POST":
        title = request.form["title"]
        amount = float(request.form["amount"])
        category = request.form["category"]
        new_expense = Expense(title=title, amount=amount, category=category)
        db.session.add(new_expense)
        db.session.commit()
        return redirect("/")
    return render_template("add_expense.html")

@app.route("/delete/<int:id>")
def delete_expense(id):
    expense = Expense.query.get_or_404(id)
    db.session.delete(expense)
    db.session.commit()
    return redirect("/")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
