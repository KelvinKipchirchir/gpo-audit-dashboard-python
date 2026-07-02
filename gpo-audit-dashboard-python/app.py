from pathlib import Path
from typing import Dict
import pandas as pd
from flask import Flask, Response, render_template, request

app = Flask(__name__)
DATA_PATH = Path(__file__).parent / 'data' / 'sample_gpo_audit.csv'


def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    return df.fillna('')


def apply_filters(df: pd.DataFrame, filters: Dict[str, str]) -> pd.DataFrame:
    filtered = df.copy()
    for column, value in filters.items():
        if value:
            filtered = filtered[filtered[column].astype(str).str.lower() == value.lower()]
    return filtered


def build_metrics(df: pd.DataFrame) -> Dict[str, int]:
    return {
        'total_gpos': len(df),
        'configured': int((df['Status'] == 'Configured').sum()),
        'needs_review': int((df['Status'] == 'Needs Review').sum()),
        'high_impact': int((df['Security Impact'] == 'High').sum()),
    }


@app.route('/')
def dashboard():
    df = load_data()
    filters = {
        'Scope': request.args.get('scope', ''),
        'Department': request.args.get('department', ''),
        'Status': request.args.get('status', ''),
        'Security Impact': request.args.get('impact', ''),
    }
    filtered = apply_filters(df, filters)
    options = {
        'scopes': sorted(df['Scope'].unique()),
        'departments': sorted(df['Department'].unique()),
        'statuses': sorted(df['Status'].unique()),
        'impacts': sorted(df['Security Impact'].unique()),
    }
    return render_template('dashboard.html', rows=filtered.to_dict(orient='records'), metrics=build_metrics(filtered), options=options, selected=filters)


@app.route('/export')
def export_csv():
    df = load_data()
    filters = {
        'Scope': request.args.get('scope', ''),
        'Department': request.args.get('department', ''),
        'Status': request.args.get('status', ''),
        'Security Impact': request.args.get('impact', ''),
    }
    csv_data = apply_filters(df, filters).to_csv(index=False)
    return Response(csv_data, mimetype='text/csv', headers={'Content-Disposition': 'attachment; filename=gpo_audit_export.csv'})


if __name__ == '__main__':
    app.run(debug=True)
