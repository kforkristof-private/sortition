# Flask Welcome Application

A simple Flask web application with a welcome page.

## Project Structure

```
Flask/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── templates/
    └── index.html     # Index page template
```

## Setup Instructions

### 1. Install Python

Make sure you have Python 3.7 or higher installed on your system.

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

On Windows:
```bash
venv\Scripts\activate
```

On macOS/Linux:
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

1. Make sure your virtual environment is activated
2. Run the application:

```bash
python app.py
```

3. Open your web browser and navigate to:
```
http://127.0.0.1:5000
```

or

```
http://localhost:5000
```

You should see the welcome page with a message.

## Stopping the Application

Press `Ctrl+C` in the terminal where the application is running.

## Development Mode

The application runs in debug mode by default, which means:
- Automatic reloading when you make changes to the code
- Detailed error messages in the browser
