# Hostel Complaint & Maintenance Manager

Course: Computational Thinking and Programming (2026CSAE100)

A menu-driven Python console application for registering, tracking and analysing
hostel maintenance complaints. Data is stored permanently in `complaints.csv`.

## Features
- Register complaints (name, room, category, description, urgency) with validation
- Auto-generated unique ID (C001, C002, ...) and automatic date
- Automatic priority from urgency (High / Medium / Low)
- View, search (ID / room / name) and filter (status, high priority, category)
- Update status (Pending / In Progress / Resolved), saved to CSV
- Analysis: totals, status counts, high-priority count, category-wise count, most common category
- Handles missing/empty CSV, invalid input and unknown IDs without crashing

## How to run
1. Install Python 3.8 or newer (no external libraries needed).
2. Open a terminal in this folder.
3. Run: `python main.py`  (or `python3 main.py`)

## Files
| File | Purpose |
|------|---------|
| main.py | The complete application |
| complaints.csv | Sample (fictional) data; created automatically if missing |
| requirements.txt | Notes that only built-in modules are used |

## Python concepts used
Variables and data types, if/elif/else, for/while loops, lists and dictionaries,
functions, CSV file handling, try-except, input validation, searching/filtering/counting.

## Team
Piyush Pandey	S26CSEU2157
Saransh Yadav	S26CSEU2141
Aditya Deo      S26CSEU2135
Aditya Swaroop	S26CSEU2166
Adhiraj Singh	S26CSEU2256
