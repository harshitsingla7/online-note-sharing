import os
from flask import Flask, render_template, request, redirect, url_for, flash, session, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from sqlalchemy import or_ # Import 'or_' for search queries

# Initialize Flask
app = Flask(__name__)

# --- 1. CONFIGURE THE APP ---
# ADD THIS:
DATABASE_URL = os.environ.get('DATABASE_URL')
if not DATABASE_URL:
    raise ValueError("No DATABASE_URL set for the application")
app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URL.replace("postgres://", "postgresql://")
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'a_super_secret_key_12345'
# ADD THIS:
# On Render, the persistent disk will be mounted at '/var/data/uploads'
# We'll set a default 'uploads' folder for local testing
UPLOAD_FOLDER = os.environ.get('UPLOAD_DIR', 'uploads')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
# We'll skip the file size limit for now, as you requested.

# Ensure the upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Initialize the database connection
db = SQLAlchemy(app)

# --- 2. DEFINE YOUR DATABASE MODELS ---
# (This is all the same as before)
class User(db.Model):
    __tablename__ = 'users'
    user_id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.TIMESTAMP, server_default=db.func.current_timestamp())
    notes = db.relationship('Note', backref='owner', lazy=True)

class Note(db.Model):
    __tablename__ = 'notes'
    note_id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    file_path = db.Column(db.String(512), nullable=False)
    owner_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    is_public = db.Column(db.Boolean, default=False)
    upload_date = db.Column(db.TIMESTAMP, server_default=db.func.current_timestamp())

class SharedNote(db.Model):
    __tablename__ = 'shared_notes'
    share_id = db.Column(db.Integer, primary_key=True)
    note_id = db.Column(db.Integer, db.ForeignKey('notes.note_id'), nullable=False)
    shared_with_user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=False)
    shared_at = db.Column(db.TIMESTAMP, server_default=db.func.current_timestamp())


# --- 3. DEFINE YOUR WEBSITE ROUTES ---

# ADD THIS
@app.route('/')
def index():
    # This is now the public homepage
    return render_template('home.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        existing_user = User.query.filter((User.username == username) | (User.email == email)).first()
        if existing_user:
            flash('Username or email already exists. Please try another.', 'danger')
            return redirect(url_for('register'))
        hashed_password = generate_password_hash(password)
        new_user = User(username=username, email=email, password_hash=hashed_password)
        db.session.add(new_user)
        db.session.commit()
        flash('Account created successfully! Please log in.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password_hash, password):
            session['user_id'] = user.user_id
            session['username'] = user.username
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password.', 'danger')
            return redirect(url_for('login'))
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    session.pop('username', None)
    flash('You have been logged out.', 'success')
    return redirect(url_for('login'))

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        flash('You must be logged in to view this page.', 'danger')
        return redirect(url_for('login'))
    return render_template('dashboard.html')

@app.route('/upload', methods=['GET', 'POST'])
def upload_note():
    if 'user_id' not in session:
        flash('You must be logged in to upload.', 'danger')
        return redirect(url_for('login'))
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        category = request.form['category']
        is_public = 'is_public' in request.form
        if 'note_file' not in request.files:
            flash('No file part', 'danger')
            return redirect(request.url)
        file = request.files['note_file']
        if file.filename == '':
            flash('No selected file', 'danger')
            return redirect(request.url)
        if file:
            filename = secure_filename(file.filename)
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(file_path)
            new_note = Note(
                title=title,
                description=description,
                category=category,
                is_public=is_public,
                file_path=filename,
                owner_id=session['user_id']
            )
            db.session.add(new_note)
            db.session.commit()
            flash('Note uploaded successfully!', 'success')
            return redirect(url_for('my_notes')) 
    return render_template('upload_note.html')

@app.route('/my-notes')
def my_notes():
    if 'user_id' not in session:
        flash('You must be logged in to view your notes.', 'danger')
        return redirect(url_for('login'))
    user_id = session['user_id']
    users_notes = Note.query.filter_by(owner_id=user_id).order_by(Note.upload_date.desc()).all()
    return render_template('my_notes.html', my_notes=users_notes)
@app.route('/about')
def about():
    return render_template('about.html')


# +++ FINAL, UPDATED EXPLORE ROUTE +++
@app.route('/explore')
def explore_notes():
    

    # Get search and filter data from the URL (e.g., /explore?search_query=python)
    search_query = request.args.get('search_query')
    category = request.args.get('category')

    # Start with the base query (find all public notes and their authors)
    base_query = db.session.query(Note, User.username)\
        .join(User, Note.owner_id == User.user_id)\
        .filter(Note.is_public == True)

    # If the user provided a search query...
    if search_query:
        # ...add a filter to the query.
        # This checks the title OR description. ilike is "case-insensitive"
        search_filter = f"%{search_query}%"
        base_query = base_query.filter(
            or_(Note.title.ilike(search_filter), Note.description.ilike(search_filter))
        )

    # If the user provided a category...
    if category:
        # ...add a filter to the query.
        base_query = base_query.filter(Note.category == category)

    # Run the final, built-up query
    public_notes = base_query.order_by(Note.upload_date.desc()).all()

    # Render the page with the results
    return render_template('explore_notes.html', public_notes=public_notes)


@app.route('/download/<filename>')
def download_file(filename):
   
    try:
        return send_from_directory(
            app.config['UPLOAD_FOLDER'], 
            filename, 
            as_attachment=True
        )
    except FileNotFoundError:
        flash('File not found.', 'danger')
        return redirect(url_for('explore_notes'))

@app.route('/delete/<int:note_id>', methods=['POST'])
def delete_note(note_id):
    if 'user_id' not in session:
        flash('You must be logged in to delete notes.', 'danger')
        return redirect(url_for('login'))
    note_to_delete = Note.query.get(note_id)
    if not note_to_delete:
        flash('Note not found.', 'danger')
        return redirect(url_for('my_notes'))
    if note_to_delete.owner_id != session['user_id']:
        flash('You do not have permission to delete this note.', 'danger')
        return redirect(url_for('my_notes'))
    try:
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], note_to_delete.file_path)
        if os.path.exists(file_path):
            os.remove(file_path)
        db.session.delete(note_to_delete)
        db.session.commit()
        flash('Note deleted successfully.', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting note: {e}', 'danger')
    return redirect(url_for('my_notes'))


# --- 4. RUN THE FLASK APPLICATION ---
# (Note: We're not adding the 413 error handler since we skipped that step)
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    # ADD THIS:
app.run(debug=False, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))