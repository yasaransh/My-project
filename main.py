"""
Hostel Complaint & Maintenance Manager
Course: Computational Thinking and Programming (2026CSAE100)

A menu-driven console application that lets hostel students register
maintenance complaints and lets administrators search, filter, update and
analyse them. All data is stored permanently in complaints.csv.
"""

import csv
import os
from datetime import date

# ----------------------------------------------------------------------
# Constants
# ----------------------------------------------------------------------
CSV_FILE = "complaints.csv"
FIELDS = ["complaint_id", "student_name", "room_number", "category",
          "description", "urgency", "priority", "date", "status"]

CATEGORIES = ["Electrical", "Plumbing", "Furniture",
              "Cleanliness", "Internet", "Other"]
URGENCY_LEVELS = ["High", "Medium", "Low"]
STATUSES = ["Pending", "In Progress", "Resolved"]


# ----------------------------------------------------------------------
# Data storage (CSV file handling)
# ----------------------------------------------------------------------
def load_complaints():
    """Read all complaints from the CSV file and return them as a list of
    dictionaries. Creates the file (with only a header row) if missing."""
    complaints = []
    try:
        if not os.path.exists(CSV_FILE):
            save_complaints(complaints)  # creates file with header
            return complaints
        with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Skip blank or damaged rows that have no complaint ID
                if row.get("complaint_id"):
                    complaints.append(row)
    except (OSError, csv.Error) as error:
        print(f"Error: could not read {CSV_FILE} ({error}).")
    return complaints


def save_complaints(complaints):
    """Write the complete list of complaints to the CSV file."""
    try:
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(complaints)
        return True
    except OSError as error:
        print(f"Error: could not save data ({error}).")
        return False


# ----------------------------------------------------------------------
# Helper functions: ID, priority, input validation
# ----------------------------------------------------------------------
def generate_complaint_id(complaints):
    """Create the next unique ID like C001, C002 ... by finding the
    largest number already used and adding one."""
    highest = 0
    for c in complaints:
        try:
            number = int(c["complaint_id"][1:])
            if number > highest:
                highest = number
        except ValueError:
            continue  # ignore IDs that do not follow the C### pattern
    return f"C{highest + 1:03d}"


def assign_priority(urgency):
    """Map the urgency chosen by the student to a priority level."""
    if urgency == "High":
        return "High"
    elif urgency == "Medium":
        return "Medium"
    else:
        return "Low"


def is_valid_room(room):
    """A room number is valid if it has 1-8 letters/digits/hyphens, at least
    one digit, and starts with a letter or digit. Examples: 101, A-204."""
    if not room or len(room) > 8 or not room[0].isalnum():
        return False
    has_digit = False
    for ch in room:
        if ch.isdigit():
            has_digit = True
        elif not (ch.isalpha() or ch == "-"):
            return False
    return has_digit


def get_choice(prompt, options):
    """Show numbered options and keep asking until a valid number is chosen.
    Returns the chosen option text."""
    while True:
        print(prompt)
        for i, option in enumerate(options, start=1):
            print(f"  {i}. {option}")
        try:
            number = int(input("Enter choice number: ").strip())
            if 1 <= number <= len(options):
                return options[number - 1]
            print(f"Error: choose a number between 1 and {len(options)}.\n")
        except ValueError:
            print("Error: please enter a number.\n")


def get_non_empty(prompt):
    """Keep asking until the user types something non-blank."""
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("Error: this field cannot be empty.")


def get_student_name():
    """Names must be non-empty and contain at least one letter."""
    while True:
        name = get_non_empty("Student name: ")
        if any(ch.isalpha() for ch in name):
            return name.title()
        print("Error: name must contain letters.")


def get_room_number():
    """Ask until a valid room number is entered."""
    while True:
        room = get_non_empty("Room number (e.g. 101 or A-204): ").upper()
        if is_valid_room(room):
            return room
        print("Error: invalid room number. Use letters/digits/hyphen, "
              "with at least one digit (max 8 characters).")


# ----------------------------------------------------------------------
# Display helpers
# ----------------------------------------------------------------------
def print_table(records):
    """Print complaints in a readable table (summary columns)."""
    header = (f"{'ID':<6}{'Student':<20}{'Room':<8}{'Category':<13}"
              f"{'Priority':<10}{'Date':<12}{'Status':<12}")
    print("\n" + header)
    print("-" * len(header))
    for c in records:
        print(f"{c['complaint_id']:<6}{c['student_name'][:19]:<20}"
              f"{c['room_number']:<8}{c['category']:<13}"
              f"{c['priority']:<10}{c['date']:<12}{c['status']:<12}")
    print(f"\nTotal records shown: {len(records)}")


def print_details(c):
    """Print every field of one complaint."""
    print("-" * 45)
    print(f"Complaint ID : {c['complaint_id']}")
    print(f"Student Name : {c['student_name']}")
    print(f"Room Number  : {c['room_number']}")
    print(f"Category     : {c['category']}")
    print(f"Description  : {c['description']}")
    print(f"Urgency      : {c['urgency']}")
    print(f"Priority     : {c['priority']}")
    print(f"Date         : {c['date']}")
    print(f"Status       : {c['status']}")


# ----------------------------------------------------------------------
# Feature functions
# ----------------------------------------------------------------------
def register_complaint(complaints):
    """Feature A/B/C: collect details, validate, assign ID + priority, save."""
    print("\n--- Register New Complaint ---")
    name = get_student_name()
    room = get_room_number()
    category = get_choice("\nSelect complaint category:", CATEGORIES)
    description = get_non_empty("\nDescribe the problem: ")
    urgency = get_choice("\nSelect urgency:", URGENCY_LEVELS)

    complaint = {
        "complaint_id": generate_complaint_id(complaints),
        "student_name": name,
        "room_number": room,
        "category": category,
        "description": description,
        "urgency": urgency,
        "priority": assign_priority(urgency),
        "date": date.today().isoformat(),
        "status": "Pending",
    }
    complaints.append(complaint)
    if save_complaints(complaints):
        print(f"\nSuccess: complaint registered with ID "
              f"{complaint['complaint_id']} (Priority: "
              f"{complaint['priority']}).")
    else:
        complaints.pop()  # keep memory and file consistent
        print("Complaint could not be saved.")


def view_complaints(complaints):
    """Feature D: show all complaints."""
    print("\n--- All Complaints ---")
    if not complaints:
        print("No complaints have been registered yet.")
        return
    print_table(complaints)


def search_complaint(complaints):
    """Feature E: search by ID, room number or student name."""
    print("\n--- Search Complaint ---")
    if not complaints:
        print("No complaints to search.")
        return
    mode = get_choice("Search by:", ["Complaint ID", "Room number",
                                     "Student name"])
    keyword = get_non_empty("Enter search text: ").lower()

    matches = []
    for c in complaints:
        if mode == "Complaint ID" and c["complaint_id"].lower() == keyword:
            matches.append(c)
        elif mode == "Room number" and c["room_number"].lower() == keyword:
            matches.append(c)
        elif mode == "Student name" and keyword in c["student_name"].lower():
            matches.append(c)

    if not matches:
        print("No matching complaint found.")
        return
    print(f"\n{len(matches)} matching complaint(s) found:")
    for c in matches:
        print_details(c)


def find_by_id(complaints, complaint_id):
    """Return the complaint with this ID, or None if it does not exist."""
    for c in complaints:
        if c["complaint_id"].lower() == complaint_id.lower():
            return c
    return None


def update_status(complaints):
    """Feature F: change a complaint's status and save it permanently."""
    print("\n--- Update Complaint Status ---")
    if not complaints:
        print("No complaints to update.")
        return
    complaint_id = get_non_empty("Enter Complaint ID (e.g. C001): ")
    complaint = find_by_id(complaints, complaint_id)
    if complaint is None:
        print(f"Error: no complaint found with ID '{complaint_id}'.")
        return

    print(f"Current status of {complaint['complaint_id']}: "
          f"{complaint['status']}")
    old_status = complaint["status"]
    complaint["status"] = get_choice("\nSelect new status:", STATUSES)
    if save_complaints(complaints):
        print(f"Success: status changed from '{old_status}' to "
              f"'{complaint['status']}'.")
    else:
        complaint["status"] = old_status  # undo if the save failed


def filter_complaints(complaints):
    """Feature G: show complaints by status, high priority or category."""
    print("\n--- Filter Complaints ---")
    if not complaints:
        print("No complaints to filter.")
        return
    option = get_choice("Show:", ["Pending complaints",
                                  "In-progress complaints",
                                  "Resolved complaints",
                                  "High-priority complaints",
                                  "Complaints of a category"])
    results = []
    if option == "Complaints of a category":
        category = get_choice("\nSelect category:", CATEGORIES)
        for c in complaints:
            if c["category"] == category:
                results.append(c)
        title = f"Category: {category}"
    else:
        for c in complaints:
            if option == "Pending complaints" and c["status"] == "Pending":
                results.append(c)
            elif (option == "In-progress complaints"
                  and c["status"] == "In Progress"):
                results.append(c)
            elif option == "Resolved complaints" and c["status"] == "Resolved":
                results.append(c)
            elif (option == "High-priority complaints"
                  and c["priority"] == "High"):
                results.append(c)
        title = option

    print(f"\nFilter result - {title}")
    if results:
        print_table(results)
    else:
        print("No complaints match this filter.")


def analyze_complaints(complaints):
    """Feature H: counting logic to produce a maintenance summary."""
    print("\n--- Complaint Analysis & Summary ---")
    if not complaints:
        print("No complaints available to analyse.")
        return

    # Dictionaries used as counters
    status_count = {s: 0 for s in STATUSES}
    category_count = {cat: 0 for cat in CATEGORIES}
    high_priority = 0

    for c in complaints:
        if c["status"] in status_count:
            status_count[c["status"]] += 1
        if c["category"] in category_count:
            category_count[c["category"]] += 1
        if c["priority"] == "High":
            high_priority += 1

    # Find the category with the highest count (maximum-finding logic)
    top_count = max(category_count.values())
    top_categories = [cat for cat, n in category_count.items()
                      if n == top_count]

    print("=" * 40)
    print("      MAINTENANCE SUMMARY")
    print("=" * 40)
    print(f"Total complaints        : {len(complaints)}")
    print(f"Pending                 : {status_count['Pending']}")
    print(f"In Progress             : {status_count['In Progress']}")
    print(f"Resolved                : {status_count['Resolved']}")
    print(f"High-priority complaints: {high_priority}")
    print("-" * 40)
    print("Category-wise count:")
    for cat, n in category_count.items():
        print(f"  {cat:<12}: {n} {'#' * n}")
    print("-" * 40)
    if len(top_categories) == 1:
        print(f"Most common category    : {top_categories[0]} "
              f"({top_count} complaints)")
    else:
        print(f"Most common categories  : {', '.join(top_categories)} "
              f"({top_count} each - tie)")
    print("=" * 40)


# ----------------------------------------------------------------------
# Menu
# ----------------------------------------------------------------------
def main_menu():
    """Show the main menu and run until the user chooses Exit."""
    complaints = load_complaints()
    while True:
        print("\n" + "=" * 40)
        print(" HOSTEL COMPLAINT & MAINTENANCE MANAGER")
        print("=" * 40)
        print("1. Register New Complaint")
        print("2. View All Complaints")
        print("3. Search Complaint")
        print("4. Update Complaint Status")
        print("5. Filter Complaints")
        print("6. View Complaint Analysis")
        print("7. Exit")
        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            register_complaint(complaints)
        elif choice == "2":
            view_complaints(complaints)
        elif choice == "3":
            search_complaint(complaints)
        elif choice == "4":
            update_status(complaints)
        elif choice == "5":
            filter_complaints(complaints)
        elif choice == "6":
            analyze_complaints(complaints)
        elif choice == "7":
            print("Thank you for using the system. Goodbye!")
            break
        else:
            print("Error: invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    try:
        main_menu()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram closed.")
