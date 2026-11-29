"""HOSTELLER'S DIARY
A simple menu-driven Python application for everyday hostel management.
"""

from datetime import date, datetime

# --------------------------------------------------------------------
# FILES AND FIXED OPTIONS
# --------------------------------------------------------------------

TRANSACTIONS_FILE = "transactions.txt"
BUDGET_FILE = "budget.txt"
LAUNDRY_FILE = "laundry.txt"
MEALS_FILE = "meals.txt"
COMPLAINTS_FILE = "complaints.txt"
TOPICS_FILE = "topics.txt"
TASKS_FILE = "tasks.txt"

EXPENSE_CATEGORIES = (
    "Food", "Travel", "Stationery", "Laundry", "Personal Care",
    "Entertainment", "Shopping", "Academic Expenses", "Other"
)
COMPLAINT_CATEGORIES = ("Fan", "Light", "Water", "Wi-Fi", "Furniture", "Other")
LAUNDRY_STATUSES = ("Submitted", "In Progress", "Ready/Collected")
COMPLAINT_STATUSES = ("Pending", "In Progress", "Resolved")
TOPIC_STATUSES = ("Remaining", "Completed")
TASK_STATUSES = ("Pending", "Completed")
MEAL_NAMES = ("Breakfast", "Lunch", "Dinner")

WEEKLY_MENU = {
    "Monday": {"Breakfast": "Poha, banana and milk", "Lunch": "Roti, dal, rice and seasonal vegetable", "Dinner": "Chole, roti, rice and salad"},
    "Tuesday": {"Breakfast": "Aloo paratha and curd", "Lunch": "Rajma, rice, roti and salad", "Dinner": "Mix veg, dal and roti"},
    "Wednesday": {"Breakfast": "Idli, sambar and chutney", "Lunch": "Kadhi, rice, roti and salad", "Dinner": "Paneer curry, roti and rice"},
    "Thursday": {"Breakfast": "Bread, butter and boiled eggs", "Lunch": "Chana dal, rice, roti and vegetable", "Dinner": "Pulao, raita and papad"},
    "Friday": {"Breakfast": "Dalia and milk", "Lunch": "Dal makhani, rice, roti and salad", "Dinner": "Aloo gobi, dal and roti"},
    "Saturday": {"Breakfast": "Chole bhature", "Lunch": "Seasonal vegetable, dal, rice and roti", "Dinner": "Veg noodles, manchurian and soup"},
    "Sunday": {"Breakfast": "Aloo paratha, curd and tea", "Lunch": "Special thali, dal, rice, roti and sweet", "Dinner": "Khichdi, curd and papad"}
}


# --------------------------------------------------------------------
# RECORD CLASSES
# --------------------------------------------------------------------

class BaseRecord:
    field_count = 0

    def get_fields(self):
        raise NotImplementedError

    def to_line(self):
        return "|".join(clean_text(f) for f in self.get_fields())

    @classmethod
    def from_line(cls, line):
        parts = line.strip().split("|")
        if len(parts) != cls.field_count:
            raise ValueError("Invalid record")
        return cls(*parts)


class Transaction(BaseRecord):
    field_count = 6

    def __init__(self, record_id, kind, amount, category, record_date, description):
        self.record_id = int(record_id)
        self.kind = kind
        self.amount = float(amount)
        self.category = category
        self.record_date = record_date
        self.description = description

    def get_fields(self):
        return [self.record_id, self.kind, f"{self.amount:.2f}", self.category, self.record_date, self.description]


class LaundryItem(BaseRecord):
    field_count = 4

    def __init__(self, record_id, item, added_date, status):
        self.record_id = int(record_id)
        self.item = item
        self.added_date = added_date
        self.status = status

    def get_fields(self):
        return [self.record_id, self.item, self.added_date, self.status]


class MealEntry(BaseRecord):
    field_count = 5

    def __init__(self, record_id, meal_date, meal, preference, feedback):
        self.record_id = int(record_id)
        self.meal_date = meal_date
        self.meal = meal
        self.preference = preference
        self.feedback = feedback

    def get_fields(self):
        return [self.record_id, self.meal_date, self.meal, self.preference, self.feedback]


class Complaint(BaseRecord):
    field_count = 5

    def __init__(self, record_id, category, description, raised_date, status):
        self.record_id = int(record_id)
        self.category = category
        self.description = description
        self.raised_date = raised_date
        self.status = status

    def get_fields(self):
        return [self.record_id, self.category, self.description, self.raised_date, self.status]


class StudyTopic(BaseRecord):
    field_count = 6

    def __init__(self, record_id, subject, topic, exam_date, status, notes):
        self.record_id = int(record_id)
        self.subject = subject
        self.topic = topic
        self.exam_date = exam_date
        self.status = status
        self.notes = notes

    def get_fields(self):
        return [self.record_id, self.subject, self.topic, self.exam_date, self.status, self.notes]


class HostelTask(BaseRecord):
    field_count = 5

    def __init__(self, record_id, title, deadline, status, description):
        self.record_id = int(record_id)
        self.title = title
        self.deadline = deadline
        self.status = status
        self.description = description

    def get_fields(self):
        return [self.record_id, self.title, self.deadline, self.status, self.description]


# --------------------------------------------------------------------
# COMMON INPUT, DISPLAY, AND FILE HELPERS
# --------------------------------------------------------------------

def clean_text(text):
    return str(text).replace("|", "/").replace("\n", " ").replace("\r", " ").strip()


def today_text():
    return date.today().strftime("%Y-%m-%d")


def ask_date(prompt, default_today=True):
    while True:
        val = input(prompt).strip()
        if not val and default_today:
            return today_text()
        try:
            if datetime.strptime(val, "%Y-%m-%d").strftime("%Y-%m-%d") == val:
                return val
        except ValueError:
            pass
        print("[ERROR] Enter a real date in YYYY-MM-DD format (example: 2026-11-29).")


def ask_amount(prompt):
    while True:
        try:
            amount = float(input(prompt).strip())
            if 0 < amount <= 10000000:
                return round(amount, 2)
            print("[ERROR] Amount must be greater than 0 and at most 10,000,000.")
        except ValueError:
            print("[ERROR] Please enter a number, for example 150 or 150.50.")


def ask_text(prompt, allow_blank=False, default=""):
    while True:
        val = clean_text(input(prompt))
        if val:
            return val
        if allow_blank:
            return default
        print("[ERROR] This field cannot be empty.")


def ask_choice(prompt, minimum, maximum):
    while True:
        val = input(prompt).strip()
        if val.isdigit() and minimum <= int(val) <= maximum:
            return int(val)
        print(f"[ERROR] Choose a number from {minimum} to {maximum}.")


def show_header(title):
    print(f"\n{'=' * 68}\n{title.center(68)}\n{'=' * 68}")


def show_options(options):
    for i, option in enumerate(options, 1):
        print(f"{i}. {option}")


def select_option(options, prompt="Enter choice: "):
    show_options(options)
    return options[ask_choice(prompt, 1, len(options)) - 1]


def next_id(records):
    return max((r.record_id for r in records), default=0) + 1


def load_records(filename, record_class):
    records = []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    try:
                        records.append(record_class.from_line(line))
                    except (ValueError, IndexError):
                        print(f"[WARNING] A damaged line in {filename} was skipped.")
    except FileNotFoundError:
        pass
    except OSError:
        print(f"[ERROR] Could not read {filename}.")
    return records


def save_records(filename, records, append=False):
    mode = "a" if append else "w"
    try:
        with open(filename, mode, encoding="utf-8") as f:
            for r in records:
                f.write(r.to_line() + "\n")
        return True
    except OSError:
        print(f"[ERROR] Could not {'save' if append else 'update'} data in {filename}.")
        return False


def update_status_helper(title, filename, record_class, statuses, label_fn, item_word):
    show_header(title)
    records = load_records(filename, record_class)
    if not records:
        print(f"No {item_word}s found.")
        return
    for r in records:
        print(f"ID {r.record_id} - {label_fn(r)} [{r.status}]")
    chosen_id = ask_choice(f"Enter {item_word} ID: ", 1, max(r.record_id for r in records))
    selected = next((r for r in records if r.record_id == chosen_id), None)
    if not selected:
        print(f"[ERROR] {item_word.capitalize()} ID not found.")
        return
    print("Choose new status:")
    selected.status = select_option(statuses, "Status number: ")
    if save_records(filename, records):
        print(f"[OK] {item_word.capitalize()} status updated to {selected.status}")


def run_menu(title, options, actions, subtitle=""):
    while True:
        show_header(title)
        if subtitle:
            print(subtitle + "\n")
        show_options(options + ["Back to main menu" if title != "HOSTELLER'S DIARY - HOSTEL LIFE MANAGEMENT" else "Exit"])
        choice = ask_choice("Enter choice: ", 1, len(options) + 1)
        if choice == len(options) + 1:
            if title == "HOSTELLER'S DIARY - HOSTEL LIFE MANAGEMENT":
                print("\nThank you for using Hosteller's Diary. Have a productive day!")
            return
        actions[choice - 1]()


def money(amount):
    return f"Rs. {amount:,.2f}"


def total_amount(records, kind, month_prefix=None):
    return sum(
        r.amount for r in records
        if r.kind == kind and (not month_prefix or r.record_date.startswith(month_prefix))
    )


# --------------------------------------------------------------------
# F1 - EXPENSE TRACKER
# --------------------------------------------------------------------

def add_income():
    show_header("ADD INCOME / POCKET MONEY")
    amount = ask_amount("Income amount (Rs.): ")
    rec_date = ask_date("Date received (YYYY-MM-DD, Enter for today): ")
    desc = ask_text("Description (Enter for Pocket Money): ", True, "Pocket Money")
    records = load_records(TRANSACTIONS_FILE, Transaction)
    rec = Transaction(next_id(records), "income", amount, "Income", rec_date, desc)
    if save_records(TRANSACTIONS_FILE, [rec], append=True):
        print(f"[OK] Income saved with ID {rec.record_id}.")


def add_expense():
    show_header("ADD EXPENSE")
    amount = ask_amount("Expense amount (Rs.): ")
    print("\nChoose a category:")
    category = select_option(EXPENSE_CATEGORIES, "Category number: ")
    rec_date = ask_date("Expense date (YYYY-MM-DD, Enter for today): ")
    desc = ask_text("Description (optional): ", True, "-")
    records = load_records(TRANSACTIONS_FILE, Transaction)
    rec = Transaction(next_id(records), "expense", amount, category, rec_date, desc)
    if save_records(TRANSACTIONS_FILE, [rec], append=True):
        print(f"[OK] Expense saved under {category} with ID {rec.record_id}.")
        check_spending_limit(False)


def view_balance():
    show_header("CURRENT BALANCE")
    records = load_records(TRANSACTIONS_FILE, Transaction)
    income, expenses = total_amount(records, "income"), total_amount(records, "expense")
    balance = income - expenses
    print(f"Total income    : {money(income)}\nTotal expenses  : {money(expenses)}\nCurrent balance : {money(balance)}")
    if balance < 0:
        print("[WARNING] Recorded expenses are greater than recorded income.")


def view_transactions():
    show_header("TRANSACTION HISTORY")
    records = load_records(TRANSACTIONS_FILE, Transaction)
    if not records:
        print("No transactions found. Add income or an expense first.")
        return
    records.sort(key=lambda r: (r.record_date, r.record_id), reverse=True)
    print("ID  TYPE       AMOUNT          CATEGORY             DATE        DESCRIPTION\n" + "-" * 86)
    for r in records:
        print(f"{r.record_id:<3} {r.kind.capitalize():<10} {money(r.amount):<15} {r.category:<20} {r.record_date:<11} {r.description[:24]}")
    print("-" * 86 + f"\nTotal records: {len(records)}")


def category_wise_expenses():
    show_header("CATEGORY-WISE EXPENSES")
    records = load_records(TRANSACTIONS_FILE, Transaction)
    totals = {}
    for r in records:
        if r.kind == "expense":
            totals[r.category] = totals.get(r.category, 0) + r.amount
    if not totals:
        print("No expenses recorded yet.")
        return
    grand_total = sum(totals.values())
    print(f"{'Category':<22} {'Amount':>15} {'Share':>10}\n" + "-" * 50)
    for cat in EXPENSE_CATEGORIES:
        if cat in totals:
            print(f"{cat:<22} {money(totals[cat]):>15} {totals[cat] / grand_total * 100:>9.1f}%")
    print("-" * 50 + f"\n{'TOTAL':<22} {money(grand_total):>15} {'100.0%':>10}")


def load_budget():
    try:
        with open(BUDGET_FILE, "r", encoding="utf-8") as f:
            limit = float(f.read().strip())
            return limit if limit > 0 else None
    except FileNotFoundError:
        return None
    except (ValueError, OSError):
        print("[WARNING] The budget file is invalid. Set the limit again.")
        return None


def set_monthly_limit():
    show_header("SET MONTHLY SPENDING LIMIT")
    limit = ask_amount("Enter monthly spending limit (Rs.): ")
    try:
        with open(BUDGET_FILE, "w", encoding="utf-8") as f:
            f.write(f"{limit}\n")
        print(f"[OK] Monthly spending limit saved: {money(limit)}")
    except OSError:
        print("[ERROR] Could not save the monthly limit.")


def check_spending_limit(show_header_first=True):
    if show_header_first:
        show_header("SPENDING LIMIT STATUS")
    limit = load_budget()
    if limit is None:
        print("No monthly limit has been set. Use option 6 to set one.")
        return
    month = today_text()[:7]
    spent = total_amount(load_records(TRANSACTIONS_FILE, Transaction), "expense", month)
    pct = spent / limit * 100
    print(f"Month           : {month}\nMonthly limit   : {money(limit)}\nSpent this month: {money(spent)}")
    print(f"Remaining       : {money(max(0, limit - spent))}\nBudget used     : {pct:.1f}%")
    if pct >= 100:
        print("[ALERT] Monthly spending limit reached or crossed!")
    elif pct >= 75:
        print("[WARNING] You are close to your monthly spending limit.")
    else:
        print("[OK] You are within your monthly spending limit.")


def financial_summary():
    show_header("FINANCIAL SUMMARY")
    records = load_records(TRANSACTIONS_FILE, Transaction)
    month = today_text()[:7]
    income, expenses = total_amount(records, "income"), total_amount(records, "expense")
    month_total = total_amount(records, "expense", month)
    print(f"Date                 : {today_text()}\nLifetime income      : {money(income)}")
    print(f"Lifetime expenses    : {money(expenses)}\nCurrent balance      : {money(income - expenses)}")
    print(f"This month's expense : {money(month_total)}")

    month_totals = {}
    for r in records:
        if r.kind == "expense" and r.record_date.startswith(month):
            month_totals[r.category] = month_totals.get(r.category, 0) + r.amount
    if month_totals:
        top_cat = max(month_totals, key=month_totals.get)
        print(f"Top category         : {top_cat} ({money(month_totals[top_cat])})")
    else:
        print("Top category         : No expenses this month")

    limit = load_budget()
    if limit is not None:
        print(f"Monthly limit        : {money(limit)}\nBudget utilization   : {month_total / limit * 100:.1f}%")


def expense_tracker_menu():
    run_menu(
        "F1 - EXPENSE TRACKER",
        ["Add income / pocket money", "Add expense", "View current balance", "View transaction history",
         "Category-wise expenses", "Set monthly spending limit", "Check spending limit", "Financial summary"],
        [add_income, add_expense, view_balance, view_transactions,
         category_wise_expenses, set_monthly_limit, check_spending_limit, financial_summary]
    )


# --------------------------------------------------------------------
# F2 - LAUNDRY AND MESS MANAGER
# --------------------------------------------------------------------

def add_laundry():
    show_header("ADD LAUNDRY ITEM")
    item = ask_text("Clothes / laundry item: ")
    records = load_records(LAUNDRY_FILE, LaundryItem)
    rec = LaundryItem(next_id(records), item, today_text(), "Submitted")
    if save_records(LAUNDRY_FILE, [rec], append=True):
        print(f"[OK] Laundry item added with ID {rec.record_id} and status Submitted.")


def list_laundry(only_pending=False):
    records = load_records(LAUNDRY_FILE, LaundryItem)
    if only_pending:
        records = [r for r in records if r.status != "Ready/Collected"]
    show_header("PENDING LAUNDRY" if only_pending else "ALL LAUNDRY ITEMS")
    if not records:
        print("No laundry items to display.")
        return
    print("ID  ITEM                         DATE        STATUS\n" + "-" * 67)
    for r in records:
        print(f"{r.record_id:<3} {r.item[:27]:<28} {r.added_date:<11} {r.status}")


def update_laundry_status():
    update_status_helper("UPDATE LAUNDRY STATUS", LAUNDRY_FILE, LaundryItem, LAUNDRY_STATUSES, lambda r: r.item, "item")


def view_today_menu():
    day_name = date.today().strftime("%A")
    show_header(f"TODAY'S MESS MENU - {day_name.upper()}")
    for meal in MEAL_NAMES:
        print(f"{meal}: {WEEKLY_MENU[day_name][meal]}")
    print("\nNote: This is a sample weekly menu and can be edited in the code.")


def mark_meal():
    show_header("MARK MEAL / FOOD FEEDBACK")
    print("Choose meal:")
    meal = select_option(MEAL_NAMES, "Meal number: ")
    pref = ask_text("Food preference (Enter for None): ", True, "None")
    fb = ask_text("Feedback (Enter for No feedback): ", True, "No feedback")
    records = load_records(MEALS_FILE, MealEntry)
    rec = MealEntry(next_id(records), today_text(), meal, pref, fb)
    if save_records(MEALS_FILE, [rec], append=True):
        print(f"[OK] {meal} marked for {today_text()}.")


def view_meal_log():
    show_header("MEAL HISTORY")
    records = load_records(MEALS_FILE, MealEntry)
    if not records:
        print("No meals have been marked yet.")
        return
    records.sort(key=lambda r: (r.meal_date, r.record_id), reverse=True)
    for r in records:
        print(f"{r.meal_date} | {r.meal} | Preference: {r.preference} | Feedback: {r.feedback}")


def laundry_mess_menu():
    run_menu(
        "F2 - LAUNDRY & MESS MANAGER",
        ["Add laundry item", "View all laundry", "View pending laundry", "Update laundry status",
         "View today's mess menu", "Mark meal / add feedback", "View meal history"],
        [add_laundry, lambda: list_laundry(False), lambda: list_laundry(True),
         update_laundry_status, view_today_menu, mark_meal, view_meal_log]
    )


# --------------------------------------------------------------------
# F3 - HOSTEL MAINTENANCE AND COMPLAINT TRACKER
# --------------------------------------------------------------------

def raise_complaint():
    show_header("RAISE HOSTEL COMPLAINT")
    print("Choose category:")
    category = select_option(COMPLAINT_CATEGORIES, "Category number: ")
    desc = ask_text("Describe the problem: ")
    records = load_records(COMPLAINTS_FILE, Complaint)
    rec = Complaint(next_id(records), category, desc, today_text(), "Pending")
    if save_records(COMPLAINTS_FILE, [rec], append=True):
        print(f"[OK] Complaint raised with ID {rec.record_id}. Status: Pending.")


def view_complaints():
    show_header("COMPLAINT HISTORY")
    records = load_records(COMPLAINTS_FILE, Complaint)
    if not records:
        print("No complaints have been recorded.")
        return
    records.sort(key=lambda r: (r.raised_date, r.record_id), reverse=True)
    print("ID  CATEGORY      DATE        STATUS          DESCRIPTION\n" + "-" * 86)
    for r in records:
        print(f"{r.record_id:<3} {r.category:<13} {r.raised_date:<11} {r.status:<15} {r.description[:36]}")


def update_complaint():
    update_status_helper(
        "UPDATE COMPLAINT STATUS", COMPLAINTS_FILE, Complaint, COMPLAINT_STATUSES,
        lambda r: f"{r.category}: {r.description}", "complaint"
    )


def delete_complaint():
    show_header("DELETE COMPLAINT")
    records = load_records(COMPLAINTS_FILE, Complaint)
    if not records:
        print("No complaints found.")
        return
    for r in records:
        print(f"ID {r.record_id} - {r.description} [{r.status}]")
    chosen_id = ask_choice("Enter complaint ID to delete: ", 1, max(r.record_id for r in records))
    updated = [r for r in records if r.record_id != chosen_id]
    if len(updated) == len(records):
        print("[ERROR] Complaint ID not found.")
    elif save_records(COMPLAINTS_FILE, updated):
        print("[OK] Complaint deleted.")


def complaint_menu():
    run_menu(
        "F3 - HOSTEL MAINTENANCE & COMPLAINTS",
        ["Raise complaint", "View complaints / history", "Update complaint status", "Delete complaint"],
        [raise_complaint, view_complaints, update_complaint, delete_complaint]
    )


# --------------------------------------------------------------------
# F4 - SYLLABUS AND EXAM PREPARATION
# --------------------------------------------------------------------

def add_topic():
    show_header("ADD SUBJECT / TOPIC")
    subject = ask_text("Subject name: ")
    topic = ask_text("Topic name: ")
    exam_date = ask_date("Exam date (YYYY-MM-DD): ", False)
    notes = ask_text("Short note / reference (Enter for None): ", True, "None")
    records = load_records(TOPICS_FILE, StudyTopic)
    rec = StudyTopic(next_id(records), subject, topic, exam_date, "Remaining", notes)
    if save_records(TOPICS_FILE, [rec], append=True):
        print(f"[OK] Topic added with ID {rec.record_id}.")


def view_topics():
    show_header("SYLLABUS TOPICS")
    records = load_records(TOPICS_FILE, StudyTopic)
    if not records:
        print("No topics added yet.")
        return
    records.sort(key=lambda r: (r.exam_date, r.subject, r.topic))
    print("ID  SUBJECT             TOPIC                    EXAM DATE   STATUS\n" + "-" * 80)
    for r in records:
        print(f"{r.record_id:<3} {r.subject[:19]:<20} {r.topic[:24]:<25} {r.exam_date:<11} {r.status}")
        if r.notes and r.notes != "None":
            print(f"    Note: {r.notes}")


def update_topic_status():
    update_status_helper(
        "UPDATE TOPIC STATUS", TOPICS_FILE, StudyTopic, TOPIC_STATUSES,
        lambda r: f"{r.subject} / {r.topic}", "topic"
    )


def syllabus_progress():
    show_header("SYLLABUS PROGRESS")
    records = load_records(TOPICS_FILE, StudyTopic)
    if not records:
        print("Add topics to calculate your preparation progress.")
        return
    grouped = {}
    for r in records:
        stats = grouped.setdefault(r.subject, [0, 0])  # [completed, total]
        stats[1] += 1
        if r.status == "Completed":
            stats[0] += 1

    print(f"{'Subject':<24} {'Completed / Total':<20} Progress\n" + "-" * 58)
    for subject, (comp, tot) in grouped.items():
        print(f"{subject:<24} {f'{comp}/{tot}':<20} {comp / tot * 100:.1f}%")
    all_comp = sum(v[0] for v in grouped.values())
    print("-" * 58 + f"\nOVERALL: {all_comp}/{len(records)} topics completed ({all_comp / len(records) * 100:.1f}%)")


def upcoming_exams():
    show_header("UPCOMING EXAMS")
    today = today_text()
    exams = sorted({(r.exam_date, r.subject) for r in load_records(TOPICS_FILE, StudyTopic) if r.exam_date >= today})
    if not exams:
        print("No upcoming exams found. Add an exam date with a topic.")
        return
    for exam_date, subject in exams:
        print(f"{exam_date} - {subject}")


def syllabus_menu():
    run_menu(
        "F4 - SYLLABUS & EXAM PREPARATION",
        ["Add subject / topic", "View all topics", "Mark topic completed / remaining",
         "Show progress percentage", "View upcoming exams"],
        [add_topic, view_topics, update_topic_status, syllabus_progress, upcoming_exams]
    )


# --------------------------------------------------------------------
# F5 - SCHEDULE AND TIME MANAGEMENT
# --------------------------------------------------------------------

def add_task():
    show_header("ADD TASK / ASSIGNMENT")
    title = ask_text("Task / assignment title: ")
    deadline = ask_date("Deadline (YYYY-MM-DD): ", False)
    desc = ask_text("Short description (Enter for None): ", True, "None")
    records = load_records(TASKS_FILE, HostelTask)
    rec = HostelTask(next_id(records), title, deadline, "Pending", desc)
    if save_records(TASKS_FILE, [rec], append=True):
        print(f"[OK] Task added with ID {rec.record_id}.")


def display_tasks(records, heading):
    show_header(heading)
    if not records:
        print("No tasks to display.")
        return
    records.sort(key=lambda t: (t.deadline, t.record_id))
    pending = [r for r in records if r.status == "Pending"]
    nearest_id = min(pending, key=lambda r: (r.deadline, r.record_id)).record_id if pending else None
    today = today_text()

    print("ID  TASK                         DEADLINE    STATUS       PRIORITY\n" + "-" * 78)
    for r in records:
        priority = ""
        if r.record_id == nearest_id:
            priority = "OVERDUE - NEAREST" if r.deadline < today else ("DUE TODAY - NEAREST" if r.deadline == today else "NEAREST DEADLINE")
        print(f"{r.record_id:<3} {r.title[:27]:<28} {r.deadline:<11} {r.status:<12} {priority}")
        if r.description and r.description != "None":
            print(f"    Note: {r.description}")


def view_all_tasks():
    display_tasks(load_records(TASKS_FILE, HostelTask), "ALL TASKS - SORTED BY DEADLINE")


def view_today_tasks():
    records = [r for r in load_records(TASKS_FILE, HostelTask) if r.deadline == today_text()]
    display_tasks(records, f"TODAY'S TASKS - {today_text()}")


def update_task_status():
    update_status_helper("UPDATE TASK STATUS", TASKS_FILE, HostelTask, TASK_STATUSES, lambda r: r.title, "task")


def schedule_menu():
    run_menu(
        "F5 - SCHEDULE & TIME MANAGEMENT",
        ["Add task / assignment", "View all tasks (sorted by deadline)", "View today's tasks", "Mark task completed / pending"],
        [add_task, view_all_tasks, view_today_tasks, update_task_status]
    )


# --------------------------------------------------------------------
# MAIN MENU
# --------------------------------------------------------------------

def main():
    run_menu(
        "HOSTELLER'S DIARY - HOSTEL LIFE MANAGEMENT",
        ["Expense Tracker", "Laundry & Mess Manager", "Hostel Maintenance & Complaint Tracker",
         "Syllabus & Exam Preparation", "Schedule & Time Management"],
        [expense_tracker_menu, laundry_mess_menu, complaint_menu, syllabus_menu, schedule_menu],
        subtitle="Manage your money, laundry, mess, complaints, studies and tasks."
    )


if __name__ == "__main__":
    main()
