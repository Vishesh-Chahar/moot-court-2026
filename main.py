from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
import pandas as pd
import html

# =========================
# CONFIG
# =========================
EXCEL_PATH = r"C:\Kaam\projects\newbinness\kanav moot\Final Participants 2026.xlsx"
INDEX_COLUMN = "Team Code"

app = FastAPI(title="QR Profile System")

# =========================
# LOAD EXCEL ONCE
# =========================
df = pd.read_excel(EXCEL_PATH, dtype=str)

# Clean column names just in case
df.columns = df.columns.str.strip()

# Set Team Code as index
df.set_index(INDEX_COLUMN, inplace=True)

# Clean index values
df.index = df.index.astype(str).str.strip()

# Replace NaN with empty strings
df = df.fillna("")

# =========================
# HTML RENDER
# =========================
def render_html(person: dict, team_code: str) -> str:
    rows = "".join(
        f"<tr><td><b>{html.escape(k)}</b></td><td>{html.escape(v)}</td></tr>"
        for k, v in person.items()
    )

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>{html.escape(team_code)}</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background: #f4f6f8;
                padding: 20px;
            }}
            .card {{
                max-width: 650px;
                margin: auto;
                background: white;
                padding: 20px;
                border-radius: 12px;
                box-shadow: 0 10px 25px rgba(0,0,0,0.08);
            }}
            h2 {{
                text-align: center;
                margin-bottom: 20px;
            }}
            table {{
                width: 100%;
                border-collapse: collapse;
            }}
            td {{
                padding: 8px;
                border-bottom: 1px solid #eee;
                vertical-align: top;
            }}
            tr:last-child td {{
                border-bottom: none;
            }}
        </style>
    </head>
    <body>
        <div class="card">
            <h2>Team Code: {html.escape(team_code)}</h2>
            <table>{rows}</table>
        </div>
    </body>
    </html>
    """

# =========================
# ROUTES
# =========================
@app.get("/person/{team_code}")
def get_person(team_code: str):
    team_code = team_code.strip()

    if team_code not in df.index:
        raise HTTPException(status_code=404, detail="Team not found")

    return df.loc[team_code].to_dict()


@app.get("/person/{team_code}/view", response_class=HTMLResponse)
def view_person(team_code: str):
    team_code = team_code.strip()

    if team_code not in df.index:
        raise HTTPException(status_code=404, detail="Team not found")

    person = df.loc[team_code].to_dict()
    return render_html(person, team_code)
