# PyAnalytics - SQLite Expense Tracker

## About the Project
PyAnalytics is a Python-based expense tracking application developed as part of my SkillMe Week 3 internship task.

This project uses SQLite to store expense records instead of CSV files. It also provides command-line commands using argparse and handles common errors.

## Features
- Store expenses in an SQLite database.
- Import expenses from CSV files.
- Add new expenses.
- Display category-wise expense totals.
- Filter expenses by month.
- Prevent duplicate expense records.
- Handle missing files and invalid data.
- Use parameterized SQL queries for safer database operations.

## Technologies Used
- Python
- SQLite
- CSV
- Argparse
- Exception Handling

## Project Structure

    skillme-week3-sqlite-expense-tracker/
    |
    |-- main.py
    |-- db.py
    |-- tracker.py
    |-- requirements.txt
    |-- data/
    |   |-- expenses.csv
    |-- README.md
    |-- expenses.db (generated automatically)

## How to Run

### 1. Import CSV Data

    python main.py import data/expenses.csv

### 2. View Expense Summary

    python main.py summary

### 3. View Monthly Summary

    python main.py summary --month 2025-03

### 4. Add a New Expense

    python main.py add --date 2025-04-10 --category Food --description Lunch --amount 150

### 5. View Available Commands

    python main.py --help

## Learning Outcomes
- Working with SQLite databases.
- Writing SQL INSERT and SELECT queries.
- Using parameterized queries.
- Implementing command-line interfaces.
- Handling errors using try/except.
- Importing CSV data into databases.

## Internship
Developed as part of the SkillMe Remote Python Internship - Week 3.
