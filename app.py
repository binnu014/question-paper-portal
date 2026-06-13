"""
Previous Year Question Paper Portal (app.py)
-------------------------------------------
A beginner-friendly Flask application for managing, searching, and downloading
college semester exam papers using an SQLite database and Bootstrap 5.

Suitable for a College Mini Project.
"""

import os
import sqlite3
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session,
    send_from_directory
)
from werkzeug.utils import secure_filename

# Initialize the Flask application
app = Flask(__name__)

# --- Configuration Settings ---
# Secret key is required to use Flask sessions (for admin login) and flash messages.
# In a real environment, keep this key secure.
app.secret_key = 'question_paper_portal_2026'

# Config for file uploads
UPLOAD_FOLDER = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'uploads')
ALLOWED_EXTENSIONS = {'pdf'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure the upload folder exists on startup
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

DATABASE = 'database.db'

# --- Database Helper Functions ---

def get_db_connection():
    """
    Establishes and returns a connection to the SQLite database.
    Setting row_factory to sqlite3.Row allows us to access columns by name (like a dictionary).
    """
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """
    Initializes the SQLite database on startup.
    Creates the 'papers' table and inserts some default mock data if the table is empty.
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Create papers table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS papers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject TEXT NOT NULL,
            semester INTEGER NOT NULL,
            year INTEGER NOT NULL,
            filename TEXT NOT NULL
        )
    ''')
    
    # Check if the table is empty to insert default mock papers for testing
    cursor.execute('SELECT COUNT(*) FROM papers')

# Initialize the database immediately on module load
init_db()

def allowed_file(filename):
    """
    Checks if the uploaded file has a valid allowed extension (like PDF).
    """
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# --- Routes and Controller Logic ---

@app.route('/')
def home():
     """
    Home page route.
    Renders the index landing page with a welcome banner and quick statistics.
    """
     conn = get_db_connection()
    # Get total numbers of papers to show dynamic count on dashboard
     total_papers = conn.execute('SELECT COUNT(*) FROM papers').fetchone()[0]
     conn.close()
     return render_template('index.html', total_papers=total_papers)


@app.route('/papers')
def view_papers():
    """
    Papers list page route.
    Handles searching by subject name & filtering by semester and year.
    """
    # Fetch optional search & filter parameters from the URL query string
    search_query = request.args.get('search', '').strip()
    sem_filter = request.args.get('semester', '').strip()
    year_filter = request.args.get('year', '').strip()

    conn = get_db_connection()
    
    # Base SQL query
    sql_query = "SELECT * FROM papers WHERE 1=1"
    query_params = []

    # Dynamically build the SQL statement based on applied filters
    if search_query:
        sql_query += " AND subject LIKE ?"
        query_params.append(f"%{search_query}%")
    
    if sem_filter:
        sql_query += " AND semester = ?"
        query_params.append(sem_filter)
        
    if year_filter:
        sql_query += " AND year = ?"
        query_params.append(year_filter)
        
    # Sort papers to show newest years first
    sql_query += " ORDER BY year DESC, subject ASC"

    papers = conn.execute(sql_query, query_params).fetchall()
    conn.close()

    return render_template(
        'papers.html', 
        papers=papers, 
        search_query=search_query,
        selected_sem=sem_filter,
        selected_year=year_filter
    )


@app.route('/admin', methods=['GET', 'POST'])
def admin_login():
    """
    Admin Login portal.
    GET: Renders login form.
    POST: Processes username/password for authentication.
    """
    # If already logged in, redirect to the upload panel
    if session.get('is_admin'):
        return redirect(url_for('upload_paper'))

    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        # Beginner-friendly hardcoded credentials (change as needed)
        if username == 'sistadmin' and password == 'Sist@2026':
            session['is_admin'] = True
            flash('Successfully logged in as Admin!', 'success')
            return redirect(url_for('upload_paper'))
        else:
            flash('Invalid username or password. Please try again.', 'danger')

    return render_template('login.html')


@app.route('/logout')
def admin_logout():
    """
    Admin Logout.
    Clears the operational session variables.
    """
    session.pop('is_admin', None)
    flash('Logged out successfully.', 'info')
    return redirect(url_for('home'))


@app.route('/upload', methods=['GET', 'POST'])
def upload_paper():
    """
    Paper upload page.
    Requires Admin authorization session.
    GET: Renders upload form.
    POST: Processes the uploaded PDF, saves onto disk, and inserts information into SQLite database.
    """
    # Protection check: Direct unauthorized students back to the login page
    if not session.get('is_admin'):
        flash('Unauthorized Access! Please log in as an Admin to upload papers.', 'warning')
        return redirect(url_for('admin_login'))

    if request.method == 'POST':
        subject = request.form.get('subject', '').strip()
        semester = request.form.get('semester')
        year = request.form.get('year')
        file = request.files.get('file')
        print("Subject =", subject)
        print("Semester =", semester)
        print("Year =", year)
        print("File =", file)
        # Simple verification checks
        print("Subject:", subject)
        print("Semester:", semester)
        print("Year:", year)
        print("File:", file)

        if not subject or not semester or not year or not file:
            flash('All form fields are required!', 'danger')
            return redirect(url_for('upload_paper'))

        if file.filename == '':
            flash('No file selected.', 'danger')
            return redirect(url_for('upload_paper'))

        if file and allowed_file(file.filename):
            # Secures the filename to prevent malicious directory-traversal attempts
            original_fname = secure_filename(file.filename)
            
            # Make the filename uniquely descriptive to avoid filename collisions
            # Example: "Object_Oriented_Programming-Sem3-2022.pdf"
            subject_slug = secure_filename(subject).replace('_', '-')
            ext = original_fname.rsplit('.', 1)[1].lower()
            filename = f"{subject_slug}_Sem{semester}_{year}.{ext}"

            # Save file to disk
            file_destination = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(file_destination)

            # Insert information record into the SQLite database
            try:
                conn = get_db_connection()
                conn.execute(
                    'INSERT INTO papers (subject, semester, year, filename) VALUES (?, ?, ?, ?)',
                    (subject, int(semester), int(year), filename)
                )
                conn.commit()
                conn.close()
                flash(f'Successfully uploaded "{subject}" paper!', 'success')
                return redirect(url_for('view_papers'))
            except Exception as e:
                flash(f'Database insert error: {str(e)}', 'danger')
        else:
            flash('Invalid file format. Only PDF, DOC, and DOCX/Word files are accepted.', 'danger')

    return render_template('upload.html')


@app.route('/download/<filename>')
def download_paper(filename):
    """
    Serves requested file dynamically from the secure uploads folder.
    """
    try:
        # standard Flask helper function to safely send files from an exact path
        return send_from_directory(
            app.config['UPLOAD_FOLDER'], 
            filename, 
            as_attachment=True
        )
    except FileNotFoundError:
        flash('Requested files could not be located on the server folder.', 'danger')
        return redirect(url_for('view_papers'))

@app.route('/delete/<int:paper_id>')
def delete_paper(paper_id):
    conn = get_db_connection()

    conn.execute(
        "DELETE FROM papers WHERE id = ?",
        (paper_id,)
    )

    conn.commit()
    conn.close()

    flash("Paper deleted successfully!", "success")
    return redirect(url_for('view_papers'))

@app.route('/preview/<filename>')
def preview_file(filename):
    return send_from_directory(
        app.config['UPLOAD_FOLDER'],
        filename
    )


# --- Custom Global Error Pages for a polished feel ---

@app.errorhandler(404)
def page_not_found(e):
    """Handles 404 Route Not Found errors."""
    return render_template('404.html'), 404

@app.errorhandler(500)
def server_error(e):
    """Handles 500 Server Internal failure errors gracefully."""
    return render_template('500.html'), 500

# Run the app locally in debug state if executed directly
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
