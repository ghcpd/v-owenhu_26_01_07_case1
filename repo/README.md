# Task Management API

A RESTful API for managing tasks and projects, built with Flask.

## 🚀 Features

- **Task Management**: Create, read, update, and delete tasks
- **Project Management**: Organize work into projects
- **Filtering**: Filter tasks by status, priority, and other attributes
- **RESTful Design**: Clean, intuitive API endpoints
- **Validation**: Comprehensive input validation
- **Modular Architecture**: Blueprint-based organization

## 📋 Requirements

- Python 3.8+
- Flask 3.0.0
- See `requirements.txt` for full dependencies

## 🛠️ Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd meta
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set environment variables (optional):
```bash
export FLASK_ENV=development  # On Windows: set FLASK_ENV=development
export PORT=5000
```

## 🏃 Running the Application

### Development Server

```bash
python main.py
```

The API will be available at `http://localhost:5000`

### Using Flask CLI

```bash
export FLASK_APP=main.py  # On Windows: set FLASK_APP=main.py
flask run
```

## 📚 API Endpoints

### Home
- `GET /` - API information and available endpoints
- `GET /api/health` - Health check

### Tasks
- `GET /api/tasks` - Get all tasks (supports filtering)
- `GET /api/tasks/<id>` - Get specific task
- `POST /api/tasks` - Create new task
- `PUT /api/tasks/<id>` - Update task
- `DELETE /api/tasks/<id>` - Delete task

### Projects
- `GET /api/projects` - Get all projects
- `GET /api/projects/<id>` - Get specific project
- `POST /api/projects` - Create new project
- `PUT /api/projects/<id>` - Update project
- `DELETE /api/projects/<id>` - Delete project

## 📝 Example Usage

### Create a Task

```bash
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Implement authentication",
    "description": "Add JWT-based authentication",
    "priority": "high",
    "status": "open"
  }'
```

### Get All Tasks

```bash
curl http://localhost:5000/api/tasks
```

### Filter Tasks by Status

```bash
curl http://localhost:5000/api/tasks?status=open&priority=high
```

## 🧪 Running Tests

```bash
python -m pytest tests/
# or
python -m unittest discover tests
```

## 📁 Project Structure

```
meta/
├── app/                    # Application package
│   ├── __init__.py        # Application factory
│   ├── config.py          # Configuration settings
│   ├── models.py          # Data models
│   ├── utils.py           # Utility functions
│   └── routes/            # Route blueprints
│       ├── __init__.py
│       ├── main.py        # Home and health routes
│       ├── tasks.py       # Task endpoints
│       └── projects.py    # Project endpoints
├── tests/                 # Test suite
│   ├── __init__.py
│   └── test_api.py        # API tests
├── .github/               # Project documentation
│   ├── ISSUES.md
│   ├── CLOSED_ISSUES.md
│   ├── PULL_REQUESTS.md
│   ├── DISCUSSIONS.md
│   ├── LABELS.md
│   ├── MILESTONES.md
│   ├── PROJECT_BOARD.md
│   ├── ISSUE_PATTERNS.md
│   ├── RELEASE_NOTES.md
│   └── ROADMAP.md
├── main.py                # Application entry point
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore rules
└── README.md             # This file
```

## ⚙️ Configuration

The application supports multiple environments:

- **Development**: Debug mode enabled, verbose logging
- **Production**: Optimized for performance and security
- **Testing**: Isolated configuration for tests

Set environment via `FLASK_ENV` variable:
```bash
export FLASK_ENV=production
```

## 🔒 Security Notes

- Change `SECRET_KEY` in production
- Use environment variables for sensitive data
- Implement authentication/authorization for production use
- Currently uses in-memory storage (add database for production)

## 🤝 Contributing

See `.github/` folder for:
- Issue tracking guidelines
- Pull request process
- Project roadmap
- Community discussions

## 📄 License

This project is provided as-is for evaluation purposes.

## 📞 Support

For issues, questions, or contributions, please refer to the documentation in the `.github/` folder.
