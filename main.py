from fastapi import FastAPI, HTTPException
import mysql.connector
from models.tasks_request import TasksRequest

app = FastAPI(title="Task Manager API", version="1.0.0")

# Connect to the database
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="task_manager"
)

cursor = mydb.cursor()

@app.get("/")
async def read_root():
    return {"message": "Welcome to Task Manager API"}

# get all tasks
@app.get("/tasks")
async def get_tasks():
    query = "select * from tasks"
    cursor.execute(query)
    results=cursor.fetchall()
    return results

# get task by id
@app.get("/tasks/{task_id}")
async def get_tasks(task_id):
    print(task_id)
    query = "select * from tasks where id ="+task_id
    cursor.execute(query)
    results=cursor.fetchall()
    if(len(results) == 0):
        raise HTTPException(status_code=404, detail="Task not found")
    return results

@app.post("/tasks")
async def create(task:TasksRequest):
    print(task.title)
    insert_query = """
    INSERT INTO tasks (status, title)
    VALUES (%s, %s)
    """
    values = (task.status, task.title)
    try:
        cursor.execute(insert_query, values)
        mydb.commit()
    except Exception as e:
        print(e)
    return {"message": "Task created successfully"}

@app.put("/tasks/{task_id}")
async def update(task_id, task:TasksRequest):
    update_query = """
    UPDATE tasks
    SET status = %s, title = %s
    WHERE id = %s
    """
    values = (task.status, task.title, task_id)
    try:
        cursor.execute(update_query, values)
        mydb.commit()
    except Exception as e:
        print(e)
    return {"message": "Task updated successfully"}

@app.delete("/tasks/{task_id}")
async def delete(task_id):
    delete_query = """
    DELETE FROM tasks
    WHERE id = %s
    """
    try:
        cursor.execute(delete_query, (task_id,))
        mydb.commit()
    except Exception as e:
        print(e)
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted successfully"}

