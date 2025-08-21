Process Monitoring System
Architecture Overview
This project consists of three main components:

Agent: A Python script that collects process information and sends it to the backend.
Backend: A Django REST API that stores process data in SQLite and serves it to the frontend.
Frontend: A web interface using jQuery and jsTree to display a process hierarchy.

Setup Instructions
Prerequisites

Python 3.8+
Node.js (for frontend dependencies, optional)
PyInstaller (for compiling agent to EXE)
Git

Backend Setup

Clone the repository:

git clone <repository-url>
cd process-monitoring-system


Create and activate a virtual environment:

python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate


Install backend dependencies:

pip install django djangorestframework psutil requests


Apply migrations:

python manage.py migrate


Run the Django server:

python manage.py runserver

Agent Setup

Navigate to the agent/ directory, which contains agent.py and agent_config.ini.
Update agent_config.ini with the correct API endpoint and key:[DEFAULT]
ApiEndpoint = http://<your-server-ip>:8000/api/processes/
ApiKey = your-api-key-here


Run the agent from the agent/ directory:

cd agent
python agent.py


To compile to EXE:

cd agent
pyinstaller --onefile agent.py

The executable (agent.exe) will be in the agent/dist/ directory. Ensure agent_config.ini is copied to the agent/dist/ directory alongside agent.exe.
Frontend Setup

The frontend is served by Django. Place index.html in the templates directory.
Access the frontend at http://localhost:8000/.

API Specification

POST /api/processes/
Authentication: Bearer token (API key)
Body: Array of process objects
Response: 201 Created on success


GET /api/processes/
Query Param: hostname (optional)
Response: List of process objects



Assumptions

Simple API key authentication for the agent
SQLite is sufficient for the database
Process data is sent every minute
Frontend refreshes hostname list every minute
Limited to 1000 most recent processes per hostname

Bonus Features Implemented

Interactive process tree with expandable/collapsible nodes
Real-time hostname selection
Responsive design with Tailwind CSS
