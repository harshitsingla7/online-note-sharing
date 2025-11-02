# 📝 Digital Notes App

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-2.0%2B-green.svg)](https://flask.palletsprojects.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Neon-orange.svg)](https://neon.tech/)

> A modern, collaborative platform for uploading, sharing, and discovering notes. Built with Flask, secure authentication, and a vibrant community library. Perfect for students, professionals, and knowledge enthusiasts! 🚀

---

## ✨ **Core Ideas**
- **Seamless Sharing**: Upload notes (PDFs, docs) with categories and toggle public/private access. 📤
- **Community Discovery**: Explore public notes via search and filters. Search titles, descriptions, or categories. 🔍
- **Secure & User-Friendly**: Role-based auth, file downloads, and deletions with owner checks. 🔒
- **Responsive Design**: Clean, modern UI with Bootstrap and custom CSS for desktop/mobile. 📱

---

## 🚀 **Features**
| Feature | Description | Icon |
|---------|-------------|------|
| **User Authentication** | Register/Login/Logout with hashed passwords. Session management. | 👤 |
| **Note Upload** | Add titles, descriptions, categories, and files. Public/private toggle. | 📎 |
| **My Notes Dashboard** | View, delete, and manage personal notes. | 📚 |
| **Public Exploration** | Browse shared notes with search/filter. Download directly. | 🌍 |
| **File Handling** | Secure uploads to `/uploads/`, downloads via routes. | 💾 |
| **Admin-Ready** | Extensible for stats, sharing logs (via `SharedNote` model). | ⚙️ |

---

## 🛠️ **Tech Stack**
- **Backend**: Flask (Python) + SQLAlchemy ORM
- **Database**: Neon (Serverless PostgreSQL) – Easy setup, scalable.
- **Frontend**: Bootstrap 5 + Custom CSS (Material-inspired gradients, responsive grids).
- **Security**: Werkzeug (password hashing), Secure filenames for uploads.
- **Deployment**: Local dev (port 5000), ready for Heroku/Render.

```mermaid
graph TD
    A[User] --> B[Flask Routes]
    B --> C[SQLAlchemy + Neon DB]
    C --> D[File Uploads /uploads/]
    B --> E[Bootstrap + Custom CSS]
    E --> F[Responsive UI]

📦 Quick Start
Prerequisites

Python 3.8+
PostgreSQL (via Neon: Free tier at neon.tech)
Git

Installation

Clone the Repo:
bashgit clone https://github.com/yourusername/digital-notes-app.git
cd digital-notes-app

Set Up Virtual Environment:
bashpython -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

Install Dependencies:
bashpip install -r requirements.txt
(Create requirements.txt with: flask flask-sqlalchemy psycopg2-binary werkzeug)
Configure Database:

Sign up at Neon for a free Postgres DB.
Update app.py with your connection string:
pythonCONNECTION_STRING = "postgresql://user:pass@host/db?sslmode=require"



Run the App:
bashpython app.py

Visit http://localhost:5000 🎉
Tables auto-create on first run.




📖 Usage Guide

Register/Login: Create an account at /register.
Upload Notes: Go to /upload – Add title, desc, category, file.
View My Notes: /my-notes – List with delete options.
Explore Public: /explore – Search/filter shared notes, download.
Logout: Clears session securely.

Pro Tip: Use categories like "Python", "Math" for better discovery! 🏷️
