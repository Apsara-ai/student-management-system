from flask import Flask, render_template, request, redirect

app = Flask(__name__)
import sqlite3

# Create DB and table if not exists
def init_db():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            name TEXT,
            roll TEXT PRIMARY KEY,
            dept TEXT,
            email TEXT
        )
    """)
    conn.commit()
    conn.close()

# Initialize DB
init_db()

def get_students():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    conn.close()
    return students


@app.route("/")
def index():
    query = request.args.get("query")
    field = request.args.get("field", "name")  # which column to search

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    if query:
        # Search in chosen field
        cursor.execute(f"""
            SELECT * FROM students
            WHERE {field} LIKE ?
            ORDER BY roll ASC
        """, ('%' + query + '%',))
    else:
        # No search → show all students sorted by Roll Number
        cursor.execute("SELECT * FROM students ORDER BY roll ASC")

    students = cursor.fetchall()
    conn.close()

    return render_template("index.html", students=students)



@app.route("/add", methods=["POST"])
def add():
    name = request.form["name"]
    roll = request.form["roll"]
    dept = request.form["dept"]
    email = request.form["email"]

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO students (name, roll, dept, email) VALUES (?, ?, ?, ?)",
                       (name, roll, dept, email))
        conn.commit()
    except sqlite3.IntegrityError:
        # Roll number already exists
        pass
    conn.close()

    return redirect("/")


@app.route("/delete", methods=["POST"])
def delete():
    roll_to_delete = request.form["roll"]
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE roll = ?", (roll_to_delete,))
    conn.commit()
    conn.close()
    return redirect("/")

@app.route("/edit/<roll>", methods=["GET"])
def edit(roll):
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE roll = ?", (roll,))
    student = cursor.fetchone()
    conn.close()
    return render_template("edit.html", student=student)
@app.route("/update", methods=["POST"])
def update():
    name = request.form["name"]
    roll = request.form["roll"]
    dept = request.form["dept"]
    email = request.form["email"]

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE students
        SET name = ?, dept = ?, email = ?
        WHERE roll = ?
    """, (name, dept, email, roll))
    conn.commit()
    conn.close()
    return redirect("/")




if __name__ == "__main__":
    app.run(debug=True)
