# GPO Audit Dashboard – Python + CSV/Excel

A Python dashboard for reviewing Group Policy Object audit data. This project was inspired by real-world Active Directory documentation work and demonstrates how infrastructure inventory data can be transformed into a simple internal reporting tool.

## Features

- Load sample GPO audit data from CSV
- View total GPOs, configured policies, disabled policies, and high-impact items
- Filter by scope, department, configuration status, and security impact
- Export filtered results to CSV
- Clean dashboard interface for internal IT review

## Tech Stack

- Python
- Flask
- Pandas
- CSV/Excel-ready data
- HTML/CSS

## Getting Started

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open the app at `http://127.0.0.1:5000/`.

## Sample Data

Sample GPO audit data is included in `data/sample_gpo_audit.csv`.

## Portfolio Notes

This project shows Python data handling, IT infrastructure documentation, Active Directory / Group Policy concepts, internal dashboard development, and process improvement reporting.
