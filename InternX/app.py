from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "internx-secret-key"


# ================= DATABASE =================

def get_db():
    connection = sqlite3.connect("internships.db")
    connection.row_factory = sqlite3.Row
    return connection


# ================= HOME =================

@app.route("/")
def home():
    return render_template("index.html")


# ================= REGISTER =================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        hashed_password = generate_password_hash(password)

        connection = get_db()

        try:

            connection.execute("""
                INSERT INTO users (name, email, password)
                VALUES (?, ?, ?)
            """, (name, email, hashed_password))

            connection.commit()
            connection.close()

            return redirect(url_for("login"))

        except sqlite3.IntegrityError:

            connection.close()

            return "Email already registered!"

    return render_template("register.html")


# ================= LOGIN =================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        connection = get_db()

        user = connection.execute("""
            SELECT *
            FROM users
            WHERE email = ?
        """, (email,)).fetchone()

        connection.close()

        if user and check_password_hash(
            user["password"],
            password
        ):

            session["user_id"] = user["id"]
            session["user_name"] = user["name"]

            return redirect(url_for("dashboard"))

        return "Invalid email or password!"

    return render_template("login.html")


# ================= SMART MATCHING =================

def calculate_match(user_skills, internship_skills):

    if not user_skills:
        return 0

    user_skills = [
        skill.strip().lower()
        for skill in user_skills.split(",")
    ]

    internship_skills = [
        skill.strip().lower()
        for skill in internship_skills.split(",")
    ]

    matched_skills = set(user_skills) & set(internship_skills)

    if not internship_skills:
        return 0

    percentage = (
        len(matched_skills) /
        len(internship_skills)
    ) * 100

    return round(percentage)


# ================= DASHBOARD =================

@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    connection = get_db()

    internships = connection.execute("""
        SELECT *
        FROM internships
    """).fetchall()

    connection.close()

    return render_template(
        "dashboard.html",
        internships=internships,
        name=session["user_name"]
    )


# ================= INTERNSHIPS =================

@app.route("/internships")
def internships():

    search = request.args.get("search", "")
    location = request.args.get("location", "all")
    skills = request.args.get("skills", "")

    connection = get_db()

    query = """
        SELECT *
        FROM internships
        WHERE 1=1
    """

    parameters = []

    # SEARCH
    if search:

        query += """
            AND (
                title LIKE ?
                OR company LIKE ?
                OR skills LIKE ?
            )
        """

        search_value = f"%{search}%"

        parameters.extend([
            search_value,
            search_value,
            search_value
        ])

    # LOCATION
    if location != "all":

        query += """
            AND location = ?
        """

        parameters.append(location)

    internships = connection.execute(
        query,
        parameters
    ).fetchall()

    connection.close()

    # SMART MATCHING
    internship_data = []

    for internship in internships:

        match = calculate_match(
            skills,
            internship["skills"]
        )

        internship_data.append({
            "id": internship["id"],
            "title": internship["title"],
            "company": internship["company"],
            "location": internship["location"],
            "stipend": internship["stipend"],
            "skills": internship["skills"],
            "description": internship["description"],
            "match": match
        })

    return render_template(
        "internships.html",
        internships=internship_data,
        search=search,
        location=location,
        skills=skills
    )


# ================= SMART RECOMMENDATION =================

@app.route("/recommend", methods=["POST"])
def recommend():

    user_skills = request.form.get("skills", "")

    connection = get_db()

    internships = connection.execute("""
        SELECT *
        FROM internships
    """).fetchall()

    connection.close()

    recommendations = []

    for internship in internships:

        match = calculate_match(
            user_skills,
            internship["skills"]
        )

        recommendations.append({
            "id": internship["id"],
            "title": internship["title"],
            "company": internship["company"],
            "location": internship["location"],
            "stipend": internship["stipend"],
            "skills": internship["skills"],
            "description": internship["description"],
            "match": match
        })

    # Highest matching internships first
    recommendations.sort(
        key=lambda x: x["match"],
        reverse=True
    )

    return render_template(
        "internships.html",
        internships=recommendations,
        skills=user_skills,
        search="",
        location="all"
    )


# ================= LOGOUT =================

@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("home"))


# ================= RUN =================

if __name__ == "__main__":
    app.run(debug=True)