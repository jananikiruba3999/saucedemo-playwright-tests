# Day 15 - a helper that READS test data from a CSV file
# This file has NO tests. It only reads data and gives it back as rows.
# Run with:  py day15/read_test_data.py
# Used by tests/test_login.py (reads the files in data/).
import csv
from pathlib import Path
from openpyxl import load_workbook

# The data/ folder NEXT TO this file. Works from any folder and on any laptop.
DATA_FOLDER = Path(__file__).parent / "data"


# Reads the Excel file and gives back all rows as a list of tuples
def read_invalid_login_excel():
    rows = []
    # Open the Excel file (a "workbook" = the whole file)
    workbook = load_workbook(DATA_FOLDER / "invalid_login.xlsx")
    # Pick the sheet that was open when it was saved (Sheet1)
    sheet = workbook.active
    # Go through rows from row 2 (row 1 is the header). values_only = give me just the values
    for row in sheet.iter_rows(min_row=2, values_only=True):
        # Each row is a tuple: position 0 = column A, 1 = B, 2 = C
        username = row[0]
        password = row[1]
        expected_error = row[2]
        # Empty Excel cells come back as None. Turn them into empty text ""
        if username is None:
            username = ""
        if password is None:
            password = ""
        # Make one tuple and add it to the list
        rows.append((username, password, expected_error))
    return rows


# Reads the CSV file and gives back all rows as a list of tuples
def read_invalid_login_data():
    rows = []
    with open(DATA_FOLDER / "invalid_login.csv") as file:
        reader = csv.DictReader(file)
        for row in reader:
            rows.append((row["username"], row["password"], row["expected_error"]))
    return rows
