import httpx
import json

BASE_URL = "http://127.0.0.1:8000"

def test_api():
    with httpx.Client(base_url=BASE_URL) as client:
        # 1. Create a project
        print("--- Creating a project ---")
        project_data = {"name": "Project 1", "description": "My first project"}
        response = client.post("/projects/", json=project_data)
        print(f"Status: {response.status_code}")
        project = response.json()
        print(f"Response: {json.dumps(project, indent=2)}")
        project_id = project["id"]

        # 2. List projects
        print("\n--- Listing projects ---")
        response = client.get("/projects/")
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")

        # 3. Create a task for the project
        print("\n--- Creating a task ---")
        task_data = {
            "title": "Task 1",
            "description": "My first task",
            "project_id": project_id
        }
        response = client.post("/tasks/", json=task_data)
        print(f"Status: {response.status_code}")
        task = response.json()
        print(f"Response: {json.dumps(task, indent=2)}")
        task_id = task["id"]

        # 4. List tasks for the project
        print("\n--- Listing tasks for project ---")
        response = client.get(f"/tasks/?project_id={project_id}")
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")

        # 5. Update task status
        print("\n--- Updating task status ---")
        update_data = {"status": "in-progress"}
        response = client.patch(f"/tasks/{task_id}", json=update_data)
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")

        # 6. Delete task
        print("\n--- Deleting task ---")
        response = client.delete(f"/tasks/{task_id}")
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")

        # 7. Delete project
        print("\n--- Deleting project ---")
        response = client.delete(f"/projects/{project_id}")
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")

if __name__ == "__main__":
    test_api()
