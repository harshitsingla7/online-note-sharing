```markdown
# 🚀 **Digital Notes Sharing System**

<div align="center">

> A full-stack web application for uploading, sharing, and discovering notes, built with **Flask** and a serverless **PostgreSQL** database. Empower your ideas—share smarter, learn faster! 🌟

</div>

<br>

## 🏆 **Project Overview**

<div align="center">
  <img src="https://placehold.co/1200x750/071227/FFFFFF?text=Digital+Notes+App+Screenshot&font=roboto" alt="Project Screenshot" width="85%" />
  <br>
  <small><i>*Note: To add your own screenshot, drag it into a "New Issue" on this repo and copy the generated URL. Replace the src above! 📸*</i></small>
</div>

---

## ✨ **Core Features**

| Feature | Description | Emoji |
|---------|-------------|-------|
| **🔐 User Authentication** | Secure registration, login, and logout with password hashing (Werkzeug). Session-based access control. | 🔐 |
| **📤 File Uploads** | Upload notes (PDFs, docs, text) with titles, descriptions, and categories. Toggle public/private visibility. | 📤 |
| **🗂️ Note Management** | Personal dashboard to view, download, and delete your notes. Owner-only permissions. | 🗂️ |
| **🌐 Public Exploration** | Discover shared notes—no login required! Browse the community library. | 🌐 |
| **🔍 Dynamic Search & Filtering** | Full-text search across titles/descriptions + category filters for easy discovery. | 🔍 |
| **🎨 Modern UI** | Responsive design with Bootstrap 5 + custom CSS themes (public vs. private layouts). Dark sidebar, gradients, and hovers! | 🎨 |

<div align="center">
  <img src="https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge&logo=github" alt="Active Status" />
</div>

---

## 🛠️ **Tech Stack**

<div align="center">

| Category | Technology | Purpose | Icon |
|----------|------------|---------|------|
| **Backend** | **Python (Flask)** | Core logic, routing, and API endpoints. | 🐍 |
| **Database** | **Neon (PostgreSQL)** | Serverless, scalable DB for users/notes. | 🗄️ |
| **ORM** | **SQLAlchemy** | Effortless DB queries and model management. | ⚡ |
| **Frontend** | **HTML5 / CSS3** | Semantic structure + custom styling (gradients, animations). | 🎨 |
| **Framework** | **Bootstrap 5** | Mobile-first responsive components. | 📱 |
| **Security** | **Werkzeug** | Password hashing + secure file handling. | 🛡️ |

</div>

<br>

```mermaid
graph TD
    A[👤 User] --> B[🚀 Flask Routes]
    B --> C[🗄️ Neon PostgreSQL]
    C --> D[📁 File Uploads]
    B --> E[🎨 Bootstrap + CSS]
    E --> F[📱 Responsive UI]
    style A fill:#e1f5fe
    style F fill:#f3e5f5
```

---

## 👥 **Meet the Team**

<div align="center">

| Name | Role | LinkedIn/GitHub |
|------|------|-----------------|
| **👤 Atinya Thakur** | Lead Developer | [@atinya-thakur](https://github.com/atinya-thakur) |
| **👤 Abhishek Mishra** | Backend Specialist | [@im-abhii](https://github.com/im-abhii) |
| **👤 Vaibhav Sharma** | Frontend Designer | [@vaibhav-sharma](https://github.com/vaibhav-sharma) |
| **👤 Angel Tiwari** | Database Architect | [@angel-tiwari](https://github.com/angel-tiwari) |
| **👤 Rabhya Tyagi** | UI/UX Contributor | [@rabhya-tyagi](https://github.com/rabhya-tyagi) |

</div>

<div align="center">
  <em>Built with ❤️ for innovative learning! Questions? Open an issue. 🚀</em>
</div>

---

## 🏃‍♂️ **How to Run Locally**

### 📦 **Prerequisites**
- **Python 3.7+** [Download](https://python.org)
- **Git** [Download](https://git-scm.com)
- **Neon Account** (Free PostgreSQL) [Sign Up](https://neon.tech)

### 🚀 **Step-by-Step Setup**

1. **Clone the Repo**  
   Open your terminal:  
   ```bash
   git clone https://github.com/im-abhii/digital-notes-app.git
   cd digital-notes-app
   ```

2. **Create & Activate Virtual Environment**  
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # Mac/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**  
   ```bash
   pip install -r requirements.txt
   ```
   *(If missing, create `requirements.txt`: `flask flask-sqlalchemy psycopg2-binary werkzeug`)*

4. **Set Up Database (Neon)**  
   - Sign up at [Neon.tech](https://neon.tech) → Create project.  
   - In SQL Editor, run this schema:  
     ```sql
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
     ```  
   - Copy your connection string (e.g., `postgresql://user:pass@host/db?sslmode=require`).  
   - In `app.py`, replace the `CONNECTION_STRING` placeholder.

5. **Launch the App**  
   ```bash
   python app.py
   ```  
   - Open [http://127.0.0.1:5000](http://127.0.0.1:5000)  
   - Tables auto-create on startup. Upload your first note! 🎉

<div align="center">
  <img src="https://img.shields.io/badge/Ready%20to%20Run-Green?style=for-the-badge&logo=play-button" alt="Run Now" />
</div>

---

## 📖 **Usage Guide**

1. **🔐 Sign Up/Login**: Head to `/register` or `/login`.  
2. **📤 Upload Notes**: Navigate to `/upload` → Fill form → Submit!  
3. **🗂️ Manage Notes**: Visit `/my-notes` → Download or delete.  
4. **🌐 Explore**: `/explore` → Search, filter, download public gems.  
5. **🚪 Logout**: Secure session clear from dashboard.

**💡 Pro Tip**: Categorize notes (e.g., "Python", "Math") for lightning-fast searches! 🏷️

---

## 📸 **Screenshots Gallery**

<div align="center">

| Home Page | Dashboard | Explore & Search |
|-----------|-----------|------------------|
| ![Home](https://placehold.co/400x250/3b82f6/FFFFFF?text=Home+Page&font=roboto) | ![Dashboard](https://placehold.co/400x250/071227/FFFFFF?text=Dashboard&font=roboto) | ![Explore](https://placehold.co/400x250/7c3aed/FFFFFF?text=Explore&font=roboto) |

</div>

*(Pro Tip: Replace placeholders with real screenshots from your app!)*

---

## 🤝 **Contributing**

We ❤️ contributions! Here's how:

1. **Fork** the repo.  
2. **Branch**: `git checkout -b feature/your-feature`.  
3. **Commit**: `git commit -m "Add your feature"`.  
4. **Push**: `git push origin feature/your-feature`.  
5. **PR**: Open a Pull Request—we'll review! 🎊  

**Bugs/Features?** [Open an Issue](https://github.com/im-abhii/digital-notes-app/issues).

<div align="center">
  <img src="https://img.shields.io/badge/Contributions-Welcome-brightgreen?style=for-the-badge&logo=git" alt="Contribute" />
</div>

---

## 📄 **License**

This project is **MIT** licensed. See [LICENSE](LICENSE) for details.  
<div align="center">
  <img src="https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge&logo=mit" alt="MIT License" />
</div>

---

## 🙌 **Acknowledgments**

- **Built with ❤️** for DBMS innovation.  
- Icons & Badges: [Shields.io](https://shields.io) + [Bootstrap Icons](https://icons.getbootstrap.com).  
- Shoutout to **Flask** & **Neon** communities—thanks for the magic! ✨  

<div align="center">
  <strong>⭐ Star us on GitHub if this sparks your next project! Questions? Ping us anytime. 🚀</strong>
</div>

<br>

---

*Last Updated: November 03, 2025 | Made with [Flask](https://flask.palletsprojects.com) & [Neon](https://neon.tech)*
```