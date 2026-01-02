from flask import Flask, jsonify, render_template

app = Flask(__name__)

# Project Model Class
class Project:
    """Model representing a portfolio project"""
    def __init__(self, id, title, description, technology_used, image_url=None):
        self.id = id
        self.title = title
        self.description = description
        self.technology_used = technology_used
        self.image_url = image_url
    
    def to_dict(self):
        """Convert project object to dictionary"""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'technology_used': self.technology_used,
            'image_url': self.image_url
        }

# In-memory storage of projects
projects_data = [
    Project(
        id=1,
        title='E-Commerce Platform',
        description='A full-stack e-commerce platform with user authentication, product catalog, shopping cart, and payment integration.',
        technology_used='Python, Flask, PostgreSQL, React, Stripe API',
        image_url='https://images.unsplash.com/photo-1758645444266-68a04fe34d4d?q=80&w=389&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D'
    ),
    Project(
        id=2,
        title='Task Management System',
        description='A collaborative task management application with real-time updates, team collaboration features, and project tracking.',
        technology_used='Django, WebSockets, Vue.js, Redis',
        image_url='https://images.unsplash.com/photo-1758799009494-7890c290250d?q=80&w=875&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D'
    ),
    Project(
        id=3,
        title='Weather Dashboard',
        description='An interactive weather dashboard that displays current weather, forecasts, and historical data with beautiful visualizations.',
        technology_used='JavaScript, D3.js, OpenWeather API, Node.js',
        image_url='https://images.unsplash.com/photo-1759347171731-13d29bb6fe76?q=80&w=387&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D'
    )
]

@app.route('/')
def home():
    """Render the main portfolio page"""
    return render_template('index.html')

@app.route('/api/projects')
def get_projects():
    """RESTful API endpoint to retrieve all projects"""
    # Convert Project objects to dictionaries
    projects_list = [project.to_dict() for project in projects_data]
    return jsonify(projects_list)

if __name__ == '__main__':
    app.run(debug=True)