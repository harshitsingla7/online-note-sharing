🚀 Digital Notes Sharing System

A full-stack web application built as a DBMS project. This platform allows users to securely upload, categorize, and share notes, with a clean interface for discovering public documents.

(How to add your own screenshot: Go to the "Issues" tab in your GitHub repo, click "New Issue," drag one of your screenshots (like image_a1ffad.jpg) into the text box. GitHub will generate a URL. Copy that URL and paste it inside the ![](...) above, then delete the new issue.)

✨ Core Features

User Authentication: Secure user registration and login system with password hashing (werkzeug.security).

File Uploads: Users can upload notes (PDFs, text files, etc.) to their personal dashboard.

Note Management: A "My Notes" dashboard where users can view, download, and delete their own uploads.

Public vs. Private: Full control over note visibility. Users can keep notes private or make them "public" for everyone to see.

Public Exploration: A public "Explore Notes" page for all users (even those not logged in) to discover public notes.

Dynamic Search & Filtering: The explore page features a live search bar (searches titles and descriptions) and one-click category filtering.

Modern UI: A custom, responsive UI theme built with style.css over a Bootstrap 5 foundation, featuring a separate "public" layout and a private "dashboard" layout.

🛠️ Technology Stack

Backend: Python with the Flask web framework.

Database: Neon (Serverless PostgreSQL).

ORM: SQLAlchemy (to manage database queries and models in Python).

Frontend: HTML5, CSS3, and Bootstrap 5 (with a custom style.css theme).

Server Logic: Deployed using Gunicorn (for production-ready hosting).

🧑‍💻 Meet the Team

This project was designed and developed by:

ATINYA THAKUR

ABHISHEK MISHRA

VAIBHAV SHARMA

ANGEL TIWARI

RABHYA TYAGI

🏃‍♂️ How to Run This Project Locally

Follow these steps to get a copy of the project running on your own computer.

1. Prerequisites

Python (3.7+): python.org

Git: git-scm.com

2. Clone the Repository

Open your terminal and clone the project.

git clone [https://github.com/im-abhii/digital-notes-app.git](https://github.com/im-abhii/digital-notes-app.git)
cd digital-notes-app


3. Create Your Own Database (Neon)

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


Copy Your Connection String: Go back to your Neon dashboard. Find the "Connection Details" widget and copy your connection string (it starts with postgres://...).

4. Configure the Project

Open the project in VS Code.

Open the app.py file.

Find this line (around line 10):

CONNECTION_STRING = "PASTE_YOUR_FULL_NEON_CONNECTION_STRING_HERE"


Replace the placeholder text with your own Neon connection string.

Save the app.py file.

5. Install Dependencies & Run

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