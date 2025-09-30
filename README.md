# Task Manager API

A simple FastAPI-based task management application.

## Getting Started

### Prerequisites

- Python 3.7+

### Installation

1. Navigate to the task-manager directory:
   ```bash
   cd task-manager
   ```

2. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:
   ```bash
   uvicorn main:app --reload
   ```

The API will be available at http://127.0.0.1:8000

## API Endpoints

- `GET /` - Welcome message
- `GET /tasks` - Get all tasks
- `GET /tasks/{task_id}` - Get a specific task by ID
- `POST /tasks` - Create a new task (requires JSON body with `status` and `title`)
- `PUT /tasks/{task_id}` - Update an existing task by ID (requires JSON body with `status` and `title`)
- `DELETE /tasks/{task_id}` - Delete a task by ID
- `GET /docs` - Interactive API documentation (Swagger UI)

## Development

To run in development mode with auto-reload:
```bash
uvicorn main:app --reload
```
