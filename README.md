🚀 Digital Notes Sharing System

<p align="center">
A full-stack web application for uploading, sharing, and discovering notes, built with Flask and a serverless PostgreSQL database.
</p>

<!-- Professional Badges -->

<p align="center">
<img src="https://www.google.com/search?q=https://img.shields.io/badge/Python-3.11-3776AB%3Fstyle%3Dfor-the-badge%26logo%3Dpython%26logoColor%3Dwhite" alt="Python Badge"/>
<img src="https://www.google.com/search?q=https://img.shields.io/badge/Flask-3.0-000000%3Fstyle%3Dfor-the-badge%26logo%3Dflask%26logoColor%3Dwhite" alt="Flask Badge"/>
<img src="https://www.google.com/search?q=https://img.shields.io/badge/PostgreSQL-Neon-336791%3Fstyle%3Dfor-the-badge%26logo%3Dpostgresql%26logoColor%3Dwhite" alt="PostgreSQL Badge"/>
<img src="https://www.google.com/search?q=https://img.shields.io/badge/HTML5-E34F26%3Fstyle%3Dfor-the-badge%26logo%3Dhtml5%26logoColor%3Dwhite" alt="HTML5 Badge"/>
<img src="https://www.google.com/search?q=https://img.shields.io/badge/CSS3-1572B6%3Fstyle%3Dfor-the-badge%26logo%3Dcss3%26logoColor%3Dwhite" alt="CSS3 Badge"/>
</p>

<!-- Project Screenshot -->

<p align="center">
<img src="https://www.google.com/search?q=https://placehold.co/1200x750/071227/FFFFFF%3Ftext%3DProject%2BScreenshot" alt="Project Screenshot" width="85%">
</p>

Note: To add your own screenshot, go to any "New Issue" in this repo, drag your image in, and copy the generated URL. Replace the src in the <img> tag above with your new URL.

✨ Core Features

🔐 User Authentication: Secure user registration and login system with password hashing (werkzeug.security).

📤 File Uploads: Users can upload notes (PDFs, text files, etc.) to their personal dashboard.

🗂️ Note Management: A "My Notes" dashboard where users can view, download, and delete their own uploads.

🔒 Public vs. Private: Full control over note visibility. Users can keep notes private or make them "public" for everyone to see.

🌐 Public Exploration: A public "Explore Notes" page for all users (even those not logged in) to discover public notes.

🔍 Dynamic Search & Filtering: The explore page features a full-text search bar and one-click category filtering.

🎨 Modern UI: A custom, responsive UI theme built with style.css over a Bootstrap 5 foundation, featuring a separate "public" layout and a private "dashboard" layout.

🛠️ Technology Stack

Category

Technology

Purpose

Backend

Python (Flask)

Core application logic and routing.

Database

Neon (PostgreSQL)

Serverless database for storing user and note data.

ORM

SQLAlchemy

To manage database queries and models in Python.

Frontend

HTML5 / CSS3

Structure and custom styling (the new theme).

Framework

Bootstrap 5

Responsive layout and pre-built components.

Security

Werkzeug

Hashing passwords and securing filenames.

🧑‍💻 Meet the Team

This project was designed and developed by:

👤 ATINYA THAKUR

👤 ABHISHEK MISHRA

👤 VAIBHAV SHARMA

👤 ANGEL TIWARI

👤 RABHYA TYAGI

🏃‍♂️ How to Run This Project Locally

Follow these steps to get a copy of the project running on your own computer.

1. 📦 Prerequisites

Python (3.7+): python.org

Git: git-scm.com

2. 🚀 Clone the Repository

Open your terminal and clone the project.

git clone [https://github.com/im-abhii/digital-notes-app.git](https://github.com/im-abhii/digital-notes-app.git)
cd digital-notes-app


3. 💾 Create Your Own Database (Neon)

You need your own cloud database to store your data.

Create Account: Go to Neon.tech and sign up for a free account.

Create Project: On your Neon dashboard, create a new project.

Run the SQL: When your project is ready, click on "SQL Editor". Copy the entire code block below and run it to create your tables.

CREATE TABLE users (
    user_id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE notes (
    note_id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    file_path VARCHAR(512) NOT NULL,
    owner_id INT NOT NULL,
    category VARCHAR(50) NOT NULL, 
    is_public BOOLEAN DEFAULT FALSE,
    upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (owner_id) REFERENCES users(user_id)
);

CREATE TABLE shared_notes (
    share_id SERIAL PRIMARY KEY,
    note_id INT NOT NULL,
    shared_with_user_id INT NOT NULL,
    shared_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (note_id) REFERENCES notes(note_id) ON DELETE CASCADE,
    FOREIGN KEY (shared_with_user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    UNIQUE(note_id, shared_with_user_id)
);


Copy Connection String: Go back to your Neon dashboard. Find the "Connection Details" widget and copy your connection string (it starts with postgres://...).

4. ⚙️ Configure the Project

Open the project in VS Code.

Open the app.py file.

Find this line (around line 10):

CONNECTION_STRING = "PASTE_YOUR_FULL_NEON_CONNECTION_STRING_HERE"


Replace the placeholder text with your own Neon connection string.

Save the app.py file.

5. ▶️ Install Dependencies & Run

Create a virtual environment:

python -m venv venv


Activate the environment:

(Windows): .\venv\Scripts\activate

(Mac/Linux): source venv/bin/activate

Install all required libraries:

pip install -r requirements.txt


Run the app:

python app.py


Your app is now running on http://127.0.0.1:5000.