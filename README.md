# Personal Portfolio Development

A simple personal portfolio web application built with Flask (Python backend)  HTML/CSS/JavaScript (frontend).

## Project Description

This application displays a portfolio of projects with their details including title, description, technology used, and images. The backend provides a RESTful API endpoint to serve project data, while the frontend dynamically fetches and displays this data.

## Features

- **Backend (Flask)**: RESTful API endpoint (`/api/projects`) that returns project data in JSON format
- **Frontend**: Responsive design with dynamic content loading using JavaScript Fetch API
- **Project Model**: Each project includes:
  - Title
  - Description
  - Technology Used
  - Image URL

## Project Structure

```
personal-portfolio-developemnt/
├── app.py                 # Flask application with API endpoint
├── templates/
│   └── index.html        # Main HTML page
├── static/
│   ├── style.css         # Styling for the portfolio
│   └── scripts.js        # JavaScript for dynamic content loading
├── README.md             # This file
└── task.md               # Project requirements
```

## Requirements

- Python 3.7 or higher
- Flask

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <repository-url>
cd personal-portfolio-developemnt
```

### 2. Create a Virtual Environment (Recommended)

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install flask
```

## Running the Application

### 1. Start the Flask Server

```bash
python app.py
```

### 2. Access the Application

Open your web browser and navigate to:
```
http://127.0.0.1:5000/
```

The application will display your portfolio projects dynamically loaded from the backend API.

### 3. API Endpoint

You can also directly access the API endpoint to view the raw JSON data:
```
http://127.0.0.1:5000/api/projects
```

## Development

### Adding New Projects

To add new projects, edit the `projects` list in `app.py`:

```python
projects = [
    {
        'id': 1,
        'title': 'Your Project Title',
        'description': 'Your project description',
        'technology_used': 'Technologies used (e.g., Python, Flask, React)',
        'image_url': 'URL to project image'
    },
    # Add more projects here
]
```

### Customizing Styles

Edit `static/style.css` to customize the appearance of your portfolio.

### Modifying Frontend Behavior

Edit `static/scripts.js` to change how projects are displayed or add new features.

## Technologies Used

- **Backend**: Python, Flask
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **API**: RESTful JSON API
