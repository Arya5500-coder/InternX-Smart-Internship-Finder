# InternX - Smart Internship Finder

InternX is a skill-based internship discovery platform that helps students
find internship opportunities matching their technical skills.

## Features

- User Registration and Login
- Skill-based Smart Matching
- Internship Search
- Location Filtering
- Match Percentage
- Save Internship
- Apply Internship
- Student Dashboard
- Responsive UI

## Technologies Used

- HTML5
- CSS3
- JavaScript
- Python
- Flask
- SQLite

## Smart Matching

InternX compares the skills entered by the student with the skills required
for each internship and calculates a match percentage.

For example:

Python, HTML, CSS

can be matched against internship requirements to find the most relevant
opportunities.

## Project Structure

InternX/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   └── internships.html
│
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── script.js

## How to Run

1. Create a virtual environment.

2. Install dependencies:

   pip install -r requirements.txt

3. Create the database:

   python database.py

4. Start the Flask application:

   python app.py

5. Open:

   http://127.0.0.1:5000

## Future Improvements

- AI-powered recommendations
- Resume-based internship matching
- Real internship APIs
- Advanced student profiles
- Application tracking