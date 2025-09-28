# Contact Book Project

A simple contact book application built with Python. This project allows users to manage their contacts, including adding, viewing, editing, and deleting contact information. The application uses a JSON file for data storage and includes a web interface.

## Features
- Add, view, edit, and delete contacts
- Persistent storage using `contacts.json`
- Command-line and web interface
- Simple HTML template for web UI

## Project Structure
```
contact_book.py         # Main contact book logic
contacts.json           # Data storage for contacts
main.py                 # Entry point for CLI or app
storage.py              # Handles data storage operations
contact_book/           # Web app module
    app.py              # Flask or web app logic
    templates/
        index.html      # Web UI template
__pycache__/            # Python cache files
```

## Getting Started

### Prerequisites
- Python 3.11+
- (Optional) Virtual environment

### Installation
1. Clone or download this repository.
2. (Optional) Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
3. Install required packages (if any):
   ```powershell
   pip install flask
   ```

### Usage
#### Command Line
Run the main script:
```powershell
python main.py
```

#### Web Interface
Start the web app:
```powershell
python contact_book/app.py
```
Then open your browser and go to `http://localhost:5000`.

## Files
- `contact_book.py`: Core contact management logic
- `storage.py`: Handles reading/writing contacts to JSON
- `main.py`: CLI entry point
- `contact_book/app.py`: Web app logic
- `templates/index.html`: Web UI template
- `contacts.json`: Stores contact data

## License
This project is licensed under the MIT License.

## Author
- Your Name
