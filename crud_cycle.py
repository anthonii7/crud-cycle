import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def show(step, method, uri, response, description):
    print(f"\n{step}: {method} {uri}")
    print(f"  Status: {response.status_code}")
    print(f"  {description}")


# 1. CREATE
new_todo = {"userId": 1, "title": "Complete Module 4", "completed": False}
response = requests.post(f"{BASE_URL}/todos", json=new_todo, timeout=10)
created = response.json()
todo_id = created.get("id")
show("1. CREATE", "POST", "/todos", response, f"Created todo with id {todo_id}: {created}")


# 2. READ
response = requests.get(f"{BASE_URL}/todos/{todo_id}", timeout=10)
if response.status_code == 200:
    show("2. READ", "GET", f"/todos/{todo_id}", response, f"Found it: {response.json()}")
else:
    show("2. READ", "GET", f"/todos/{todo_id}", response,
         "Not found - JSONPlaceholder fakes the POST and doesn't really save it.")
    # use a todo that really exists so the rest of the cycle still shows something
    todo_id = 1
    print(f"  Switching to todo {todo_id} (a real one) for the rest of the steps.")


# 3. UPDATE (PATCH = only send the field that changed)
response = requests.patch(f"{BASE_URL}/todos/{todo_id}", json={"completed": True}, timeout=10)
show("3. UPDATE", "PATCH", f"/todos/{todo_id}", response, f"Server sent back: {response.json()}")


# 4. READ AGAIN
response = requests.get(f"{BASE_URL}/todos/{todo_id}", timeout=10)
todo = response.json()
if todo.get("completed"):
    result = "Update confirmed - completed is True."
else:
    result = "completed is still False - the fake API doesn't keep changes, but a real API would."
show("4. READ AGAIN", "GET", f"/todos/{todo_id}", response, result)


# 5. DELETE
response = requests.delete(f"{BASE_URL}/todos/{todo_id}", timeout=10)
show("5. DELETE", "DELETE", f"/todos/{todo_id}", response, "Delete request sent.")


# 6. VERIFY
response = requests.get(f"{BASE_URL}/todos/{todo_id}", timeout=10)
if response.status_code == 404:
    result = "404 Not Found - the todo is gone."
else:
    result = "Still there - the fake API doesn't really delete. A real API would return 404 here."
show("6. VERIFY", "GET", f"/todos/{todo_id}", response, result)
