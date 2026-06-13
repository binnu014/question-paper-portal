# SIST College - Previous Year Question Paper Portal

A complete, beginner-friendly Python Flask and SQLite application designed for academic libraries or student resource management. Students can easily browse, filter, or search previous semester exam papers, while educators can securely upload past papers via the administrative dashboard.

---

## 📂 Project Structure

The project has been cleaned up and is structured as a pure Flask application:

```text
├── app.py              # Main Flask server & route controllers
├── init_db.py          # Database initializer script
├── database.db         # SQLite Database (generated on startup)
├── requirements.txt    # Python package dependencies
├── .gitignore          # Git exclusion config
├── static/             # Client-side static assets
│   ├── css/
│   │   └── style.css   # Custom, high-contrast stylesheet
│   └── js/
│       └── script.js   # Dynamic interaction & instant filtering JS
├── templates/          # Jinja2 HTML templates
│   ├── index.html      # Welcome Dashboard view
│   ├── papers.html     # Browse/filter/search papers table list
│   ├── upload.html     # Administrative file uploader panel
│   ├── login.html      # Administrative portal login
│   ├── 404.html        # Custom 404 not found page
│   └── 500.html        # Custom 500 server error page
└── uploads/            # Secure directory holding physical PDF files
```

---

## 💻 Local Setup Instructions (VS Code)

Follow these clear, step-by-step instructions to run the application on your computer:

### 1. Prerequisites
Make sure you have **Python 3.8+** installed on your system. You can verify it by opening your terminal or command prompt and running:
```bash
python --version
```

### 2. Open Project in VS Code
1. Open Visual Studio Code.
2. Select **File > Open Folder...** and select the root directory of this project.

### 3. Create a Python Virtual Environment (Recommended)
Isolate your development dependencies inside a dedicated virtual environment:

- **Windows:**
  ```bash
  python -m venv venv
  venv\Scripts\activate
  ```
- **macOS / Linux:**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

### 4. Install Dependencies
Once the virtual environment is active, install the necessary Python packages using pip:
```bash
pip install -r requirements.txt
```

### 5. Initialize the Database
Run the schema setup script. This will prepare `database.db` and insert initial sample question papers automatically so you have records to browse:
```bash
python init_db.py
```

### 6. Start the Flask Application
Run the main server module:
```bash
python app.py
```
*Note: The app is configured to listen on `http://127.0.0.1:5000` inside your web browser.*

---

## 🛠️ VS Code Debugging Support (`.vscode/launch.json`)

To debug your Flask application seamlessly inside VS Code, you can create a debug launch configuration:

1. Click on the **Run & Debug** icon on the side activity bar (or press `Ctrl+Shift+D` / `Cmd+Shift+D`).
2. Click **create a launch.json file**, then select **Python** followed by **Flask**.
3. Alternatively, copy and paste the following configuration inside a file named `.vscode/launch.json` at your project root:

```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Python: Flask Server",
            "type": "debugpy",
            "request": "launch",
            "module": "flask",
            "env": {
                "FLASK_APP": "app.py",
                "FLASK_DEBUG": "1"
            },
            "args": [
                "run",
                "--no-debugger",
                "--no-reload"
            ],
            "jinja": true,
            "autoSignIntoDebug": true
        }
    ]
}
```

Now you can simply press **F5** or click the Green Play button to start debugging your backend with breakpoints!

---

## 🔒 Session & Security Details
- **Admin Dashboard Login Url:** `/admin`
- **Default Username:** `admin`
- **Default Password:** `admin123`
- *Physical upload files are renamed and saved safely using unique hashes of form records inside `/uploads`.*
