import hashlib
import os

import psycopg
from flask import Flask, render_template_string, request

app = Flask(__name__)

# "db" is the name of the database service in compose.yaml.
DATABASE_URL = os.environ["DATABASE_URL"]

PAGE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Love Calculator</title>
  <style>
    body { font-family: system-ui, sans-serif; background: #fff0f4; color: #3a1020;
           max-width: 420px; margin: 40px auto; padding: 0 16px; text-align: center; }
    input, button { width: 100%; box-sizing: border-box; padding: 12px; margin: 6px 0;
                    border: 1px solid #e59ab3; border-radius: 8px; font-size: 16px; }
    button { background: #d6336c; color: white; border: 0; cursor: pointer; }
    .score { font-size: 48px; font-weight: bold; color: #d6336c; margin: 8px; }
    ul { list-style: none; padding: 0; }
    li { background: white; margin: 6px 0; padding: 10px; border-radius: 8px; }
  </style>
</head>
<body>
  <h1>&#10084; Love Calculator</h1>
  <form method="post">
    <input name="name1" placeholder="Your name" maxlength="50" required>
    <input name="name2" placeholder="Their name" maxlength="50" required>
    <button>Calculate</button>
  </form>

  {% if result %}
    <p>{{ result[0] }} and {{ result[1] }}</p>
    <div class="score">{{ result[2] }}%</div>
  {% endif %}

  <h2>Recent results</h2>
  <ul>
    {% for row in history %}
      <li>{{ row[0] }} + {{ row[1] }} = <b>{{ row[2] }}%</b></li>
    {% else %}
      <li>No results yet</li>
    {% endfor %}
  </ul>
</body>
</html>
"""


def connect():
    return psycopg.connect(DATABASE_URL)


def create_table():
    with connect() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS results (
                id SERIAL PRIMARY KEY,
                name1 TEXT NOT NULL,
                name2 TEXT NOT NULL,
                score INTEGER NOT NULL
            )
            """
        )


def love_score(name1, name2):
    """The same two names always give the same score, in either order."""
    pair = "+".join(sorted([name1.lower(), name2.lower()]))
    return int(hashlib.sha256(pair.encode()).hexdigest(), 16) % 101


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    with connect() as conn:
        if request.method == "POST":
            name1 = request.form.get("name1", "").strip()[:50]
            name2 = request.form.get("name2", "").strip()[:50]
            if name1 and name2:
                result = (name1, name2, love_score(name1, name2))
                conn.execute(
                    "INSERT INTO results (name1, name2, score) VALUES (%s, %s, %s)",
                    result,
                )
        history = conn.execute(
            "SELECT name1, name2, score FROM results ORDER BY id DESC LIMIT 10"
        ).fetchall()
    return render_template_string(PAGE, result=result, history=history)


create_table()
