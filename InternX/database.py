import sqlite3

connection = sqlite3.connect("internships.db")

cursor = connection.cursor()


# ================= USERS TABLE =================

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
""")


# ================= INTERNSHIPS TABLE =================

cursor.execute("""
CREATE TABLE IF NOT EXISTS internships (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    company TEXT NOT NULL,
    location TEXT NOT NULL,
    stipend TEXT NOT NULL,
    skills TEXT NOT NULL,
    description TEXT NOT NULL
)
""")


# ================= SAMPLE INTERNSHIPS =================

cursor.execute("SELECT COUNT(*) FROM internships")

count = cursor.fetchone()[0]


if count == 0:

    internships = [

        (
            "Python Developer Intern",
            "TechNova Solutions",
            "Remote",
            "₹15,000/month",
            "Python, Flask, SQL",
            "Work on Python web applications and backend development."
        ),

        (
            "Frontend Developer Intern",
            "WebCraft Technologies",
            "Bangalore",
            "₹12,000/month",
            "HTML, CSS, JavaScript",
            "Build responsive and interactive websites."
        ),

        (
            "Full Stack Developer Intern",
            "CodeSphere",
            "Delhi",
            "₹18,000/month",
            "HTML, CSS, JavaScript, Python",
            "Develop complete web applications using frontend and backend technologies."
        ),

        (
            "Java Developer Intern",
            "Innovate Labs",
            "Pune",
            "₹14,000/month",
            "Java, SQL, Git",
            "Work on Java applications and database systems."
        ),

        (
            "Data Analyst Intern",
            "DataVision",
            "Mumbai",
            "₹16,000/month",
            "Python, SQL, Excel",
            "Analyze datasets and create meaningful business insights."
        ),

        (
            "Web Development Intern",
            "PixelWorks",
            "Remote",
            "₹10,000/month",
            "HTML, CSS, JavaScript",
            "Create modern responsive web interfaces."
        )

    ]


    cursor.executemany("""
        INSERT INTO internships
        (title, company, location, stipend, skills, description)
        VALUES (?, ?, ?, ?, ?, ?)
    """, internships)


connection.commit()

connection.close()


print("Database created successfully!")
print("Users table ready!")
print("Internships table ready!")