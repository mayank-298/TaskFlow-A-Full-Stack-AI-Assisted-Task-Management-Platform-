# TaskFlow — Full-Stack AI-Assisted Task Management Platform

TaskFlow is a full-stack task and project management application built with **FastAPI, SQLAlchemy, SQLite, HTML, CSS and JavaScript**.

It provides task CRUD operations, search, sorting, pagination, statistics, custom algorithms, and an AI-assisted Quick-Add feature using a deterministic mock parser.

## Features

* User and Project management
* Complete Task CRUD
* Task search and sorting
* Task pagination
* Project/task statistics
* SQLAlchemy relational database
* FastAPI dependency injection
* Custom request logging middleware
* CORS configuration
* Insertion Sort
* Binary Search
* Linear Search
* Algorithm comparison benchmarks
* AI Quick-Add with zero API keys
* Frontend dashboard
* Add, Edit and Delete tasks
* Client-side validation
* localStorage task caching
* Responsive design

## Project Structure

```text
taskflow/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   ├── dependencies.py
│   ├── users.py
│   ├── projects.py
│   ├── tasks.py
│   ├── algorithms.py
│   ├── ai_parser.py
│   ├── middleware.py
│   ├── check_algorithms.py
│   ├── benchmark.py
│   ├── database.db
│   └── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── styles.css
│   └── script.js
│
└── README.md
```

## Technologies Used

* Python
* FastAPI
* SQLAlchemy
* Pydantic
* SQLite
* HTML5
* CSS3
* JavaScript
* REST API

## Environment Setup

Open a terminal in the `backend` directory.

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows Git Bash:

```bash
source venv/Scripts/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Backend

From the `backend` directory:

```bash
python -m uvicorn main:app --reload --port 8001
```

The backend will run at:

```text
http://127.0.0.1:8001
```

FastAPI Swagger documentation:

```text
http://127.0.0.1:8001/docs
```

## Running the Frontend

Open the `frontend` directory using VS Code Live Server.

The frontend should run at:

```text
http://127.0.0.1:5500
```

The frontend communicates with the FastAPI backend using the Fetch API.

The backend CORS configuration allows the frontend origin:

```text
http://127.0.0.1:5500
```

## API Endpoints

### 1. User Endpoints

#### Create User

**POST** `/users/`

Example request:

```json
{
  "name": "Samiksha",
  "email": "samiksha@gmail.com"
}
```

Example response:

```json
{
  "id": 1,
  "name": "Samiksha",
  "email": "samiksha@gmail.com"
}
```

Status: `201 Created`

#### List Users

**GET** `/users/`

Example response:

```json
[
  {
    "id": 1,
    "name": "Samiksha",
    "email": "samiksha@gmail.com"
  }
]
```

Status: `200 OK`

---

### 2. Project Endpoints

#### Create Project

**POST** `/projects/`

Example request:

```json
{
  "name": "TaskFlow Project",
  "owner_id": 1
}
```

Example response:

```json
{
  "id": 1,
  "name": "TaskFlow Project",
  "owner_id": 1
}
```

Status: `201 Created`

#### List Projects

**GET** `/projects/`

Example response:

```json
[
  {
    "id": 1,
    "name": "TaskFlow Project",
    "owner_id": 1
  }
]
```

Status: `200 OK`

---

### 3. Task Endpoints

#### Create Task

**POST** `/tasks/`

Example request:

```json
{
  "title": "Complete FastAPI Assignment",
  "status": "Pending",
  "priority": "high",
  "due_date": "2026-08-10",
  "project_id": 1
}
```

Example response:

```json
{
  "title": "Complete FastAPI Assignment",
  "status": "Pending",
  "priority": "high",
  "due_date": "2026-08-10",
  "project_id": 1,
  "id": 1
}
```

Status: `201 Created`

#### List Tasks

**GET** `/tasks/`

Example response:

```json
[
  {
    "title": "Complete FastAPI Assignment",
    "status": "Pending",
    "priority": "high",
    "due_date": "2026-08-10",
    "project_id": 1,
    "id": 1
  }
]
```

Status: `200 OK`

#### Get Task by ID

**GET** `/tasks/{task_id}`

Example:

```text
GET /tasks/1
```

Example response:

```json
{
  "title": "Complete FastAPI Assignment",
  "status": "Pending",
  "priority": "high",
  "due_date": "2026-08-10",
  "project_id": 1,
  "id": 1
}
```

Status: `200 OK`

If the task does not exist:

```json
{
  "detail": "Task not found"
}
```

Status: `404 Not Found`

#### Update Task

**PUT** `/tasks/{task_id}`

Example request:

```json
{
  "title": "Complete FastAPI Project",
  "status": "Completed",
  "priority": "high",
  "due_date": "2026-08-10",
  "project_id": 1
}
```

Example response:

```json
{
  "title": "Complete FastAPI Project",
  "status": "Completed",
  "priority": "high",
  "due_date": "2026-08-10",
  "project_id": 1,
  "id": 1
}
```

Status: `200 OK`

#### Delete Task

**DELETE** `/tasks/{task_id}`

Example:

```text
DELETE /tasks/1
```

Status: `200 OK`

---

### 4. Search Tasks

**GET** `/tasks/search`

Search by status or priority.

Example:

```text
GET /tasks/search?status=Pending&priority=high
```

Example response:

```json
[
  {
    "title": "Complete FastAPI Assignment",
    "status": "Pending",
    "priority": "high",
    "due_date": "2026-08-10",
    "project_id": 1,
    "id": 1
  }
]
```

Status: `200 OK`

---

### 5. Sort Tasks

**GET** `/tasks/sort`

Example:

```text
GET /tasks/sort?order=desc
```

Example response:

```json
[
  {
    "title": "Complete FastAPI Assignment",
    "status": "Pending",
    "priority": "high",
    "due_date": "2026-08-10",
    "project_id": 1,
    "id": 1
  }
]
```

Status: `200 OK`

---

### 6. Paginate Tasks

**GET** `/tasks/paginate`

Example:

```text
GET /tasks/paginate?skip=0&limit=5
```

Example response:

```json
[
  {
    "title": "Complete FastAPI Assignment",
    "status": "Pending",
    "priority": "high",
    "due_date": "2026-08-10",
    "project_id": 1,
    "id": 1
  }
]
```

Status: `200 OK`

---

### 7. Task Statistics

**GET** `/tasks/stats`

Example response:

```json
{
  "total_tasks": 1,
  "completed_tasks": 0,
  "pending_tasks": 1
}
```

Status: `200 OK`

---

### 8. Algorithm Search

**GET** `/tasks/search?title=<title>&algo=binary`

Example:

```text
GET /tasks/search?title=Complete%20FastAPI%20Assignment&algo=binary
```

The endpoint searches the real task data using the custom binary-search algorithm.

For linear search:

```text
GET /tasks/search?title=Complete%20FastAPI%20Assignment&algo=linear
```

Status: `200 OK` when found, `404 Not Found` when the exact title does not exist.

---

### 9. AI Quick-Add

**POST** `/tasks/quick-add`

Example request:

```json
{
  "description": "Finish the report next Friday, it's urgent",
  "project_id": 1
}
```

Example response:

```json
{
  "title": "Finish the report , it's",
  "status": "Pending",
  "priority": "high",
  "due_date": "next friday",
  "project_id": 1,
  "id": 2
}
```

Status: `201 Created`

The Quick-Add parser works without an API key or network connection.

## Algorithms Engine

TaskFlow uses custom hand-written algorithms instead of Python's built-in sorting functions.

### Insertion Sort

`insertion_sort(records, key)` sorts the records in place.

The algorithm starts from the second element, compares it with previous elements, shifts larger elements to the right, and inserts the current element into its correct position.

**Time complexity:**

* Best case: **O(n)**
* Worst case: **O(n²)**
* Space complexity: **O(1)** auxiliary space

### Binary Search

`binary_search(sorted_records, target_value, key)` searches a sorted list using the low, high and middle pointer approach.

It returns the matching index or `-1` when the value is not found.

**Time complexity:**

* Best case: **O(1)**
* Worst case: **O(log n)**

### Linear Search

`linear_search(records, target_value, key)` scans records from the beginning and returns the index of the first matching value.

**Time complexity:**

* Best case: **O(1)**
* Worst case: **O(n)**

### Algorithm Endpoints

The custom algorithms are integrated into the real TaskFlow backend.

```text
GET /tasks?sort=priority
```

This endpoint fetches real tasks from the database, converts priorities into comparable ranks:

```text
low = 1
medium = 2
high = 3
```

and then uses `insertion_sort()` to produce the ordering.

Task title search is available through:

```text
GET /tasks/search?title=<title>&algo=binary
```

or:

```text
GET /tasks/search?title=<title>&algo=linear
```

Binary search first sorts the in-memory index using the custom insertion sort, while linear search scans the index directly.

## Benchmark Results

The benchmark was run using three data sizes.

| Data Size | Insertion Sort Comparisons | Binary Search Comparisons | Linear Search Comparisons |
| --------: | -------------------------: | ------------------------: | ------------------------: |
|        10 |                          9 |                         3 |                         6 |
|       500 |                     31,259 |                         9 |                       251 |
|     3,000 |                  1,820,009 |                        11 |                     1,501 |

### Benchmark Command

```bash
python benchmark.py
```

### Comparison

The benchmark shows that insertion sort becomes increasingly expensive as the number of records grows. For 3,000 records it required 1,820,009 comparisons, while binary search required only 11 comparisons for the tested lookup. Linear search required 1,501 comparisons for the same 3,000-record dataset. Since TaskFlow users are expected to list and sort tasks repeatedly during the day while adding or renaming tasks less frequently, paying the sorting cost can be useful when the resulting sorted data is reused for searches or repeated views. However, the application should avoid unnecessarily re-sorting the same data when it is not required.

## Algorithm Validation

The algorithm validation script checks the required edge cases and counting functions.

Run:

```bash
python check_algorithms.py
```

Expected output includes:

```text
PASS: Empty List
PASS: Single Element
PASS: Binary First
PASS: Binary Middle
PASS: Binary Last
PASS: Binary Not Found
PASS: Linear Found
PASS: Linear Not Found
PASS: Insertion Sort Count
PASS: Binary Search Count
PASS: Linear Search Count
```

All implemented algorithm checks pass successfully.


## AI Quick-Add

TaskFlow provides an AI-assisted Quick-Add endpoint that converts a plain-English task description into a structured task.

### Endpoint

```text
POST /tasks/quick-add
```

Example request:

```json
{
  "description": "Finish the report next Friday, it's urgent",
  "project_id": 1
}
```

The default implementation uses a deterministic rule-based mock parser. It requires:

* No API key
* No network connection
* No paid third-party service

The parser determines the task priority, title and due-date hint from the description.

### Prompting Technique

The Quick-Add feature follows a **zero-shot prompting structure**. The system message describes the expected parsing behavior and the user message contains the task description. No collection of demonstrations is required for the deterministic baseline because the parser follows explicit rules. This keeps token usage lower than a few-shot approach while providing predictable behavior. The mock parser provides deterministic results, making the feature reliable and easy to test without an external LLM service.

### Quick-Add Examples

#### Example 1

Input:

```text
This is urgent, mark it ASAP please
```

Output:

```json
{
  "title": "This is , mark it please",
  "priority": "high",
  "due_date_hint": null
}
```

#### Example 2

Input:

```text
Finish the report next Friday, it's urgent
```

Output:

```json
{
  "title": "Finish the report , it's",
  "priority": "high",
  "due_date_hint": "next friday"
}
```

#### Example 3

Input:

```text
tomorrow review tomorrow
```

Output:

```json
{
  "title": "review",
  "priority": "medium",
  "due_date_hint": "tomorrow"
}
```

#### Example 4

Input:

```text
Prepare deployment whenever
```

Output:

```json
{
  "title": "Prepare deployment",
  "priority": "low",
  "due_date_hint": null
}
```

#### Example 5

Input:

```text
Submit the project next monday ASAP
```

Output:

```json
{
  "title": "Submit the project",
  "priority": "high",
  "due_date_hint": "next monday"
}
```

## Git Workflow

The repository uses Git for version control.

A feature branch is created from `main`, changes are committed multiple times, and the feature branch is merged back into `main`.

Example workflow:

```bash
git checkout -b feature/taskflow

git add .
git commit -m "Add TaskFlow backend"

git add .
git commit -m "Add algorithms and AI quick add"

git checkout main
git merge feature/taskflow
```

The repository history should contain the feature branch and merge history.

## Final Project Checklist

* [x] FastAPI backend
* [x] SQLAlchemy database
* [x] Users table
* [x] Projects table
* [x] Tasks table
* [x] Task CRUD
* [x] Project CRUD requirements
* [x] User CRUD requirements
* [x] Search
* [x] Sorting
* [x] Pagination
* [x] Statistics
* [x] Dependency injection
* [x] Middleware
* [x] CORS
* [x] Frontend dashboard
* [x] Responsive CSS
* [x] Add/Edit/Delete tasks
* [x] localStorage
* [x] Insertion Sort
* [x] Binary Search
* [x] Linear Search
* [x] Algorithm checks
* [x] Benchmark
* [x] AI Quick-Add
* [x] Mock parser
* [x] README documentation

## Conclusion

TaskFlow integrates a relational FastAPI backend, algorithmic task processing, an AI-assisted Quick-Add feature and a responsive JavaScript dashboard into one full-stack application.



## Testing

The backend APIs can be tested using the FastAPI Swagger UI at
http://127.0.0.1:8001/docs.

## Algorithm Checks

Run the algorithm validation with:

python check_algorithms.py


## Project Status

TaskFlow includes the FastAPI backend, algorithm engine, AI quick-add parser, and frontend dashboard.
