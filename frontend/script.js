
const API = "https://taskflow-backend-kmz9.onrender.com";

const taskForm = document.getElementById("taskForm");
const taskList = document.getElementById("taskList");
const title = document.getElementById("title");
const dueDate = document.getElementById("due_date");
const priority = document.getElementById("priority");
const projectId = document.getElementById("project_id");
const titleError = document.getElementById("titleError");

// Load cached data first
const cache = localStorage.getItem("tasks");

if (cache) {
    renderTasks(JSON.parse(cache));
}

// Load tasks from backend
async function loadTasks() {

    const response = await fetch(`${API}/tasks/`);
    const data = await response.json();

    localStorage.setItem("tasks", JSON.stringify(data));

    updateStats(data);
    renderTasks(data);
}


// Render tasks
function renderTasks(tasks) {

    updateStatistics(tasks);
    taskList.innerHTML = "";

    tasks.forEach(task => {

        const card = document.createElement("div");
        card.className = "task-card";

        // Completed task styling
        if (task.status === "Completed") {
            card.classList.add("completed");
        }

        // Task header
        const taskTop = document.createElement("div");
        taskTop.className = "task-top";

        const h3 = document.createElement("h3");
        h3.textContent = task.title;

        const priority = document.createElement("span");
        priority.className = `priority-badge ${task.priority}`;
        priority.textContent =
            task.priority.charAt(0).toUpperCase() + task.priority.slice(1);

        taskTop.appendChild(h3);
        taskTop.appendChild(priority);

        // Task information
        const taskInfo = document.createElement("div");
        taskInfo.className = "task-info";

        const status = document.createElement("span");
        status.className =
            task.status === "Completed"
                ? "status-badge completed-status"
                : "status-badge pending-status";

        status.textContent = task.status;

        const due = document.createElement("span");
        due.className = "task-detail";
        due.textContent = `📅 ${task.due_date}`;

        const project = document.createElement("span");
        project.className = "task-detail";
        project.textContent = `📁 Project ${task.project_id}`;

        taskInfo.appendChild(status);
        taskInfo.appendChild(due);
        taskInfo.appendChild(project);

        // Action buttons
        const actions = document.createElement("div");
        actions.className = "actions";

        const editBtn = document.createElement("button");
        editBtn.textContent = "✏️ Edit";
        editBtn.className = "edit-btn";

        editBtn.addEventListener("click", () => editTask(task));

        const completeBtn = document.createElement("button");
        completeBtn.textContent =
            task.status === "Completed" ? "↩️ Pending" : "✅ Complete";
        completeBtn.className = "complete-btn";

        completeBtn.addEventListener("click", () => completeTask(task));

        const deleteBtn = document.createElement("button");
        deleteBtn.textContent = "🗑️ Delete";
        deleteBtn.className = "delete-btn";

        deleteBtn.addEventListener("click", () => deleteTask(task.id));

        actions.appendChild(editBtn);
        actions.appendChild(completeBtn);
        actions.appendChild(deleteBtn);

        // Build task card
        card.appendChild(taskTop);
        card.appendChild(taskInfo);
        card.appendChild(actions);

        taskList.appendChild(card);
    });
}



// Validation
function validateForm() {

    if (title.value.trim() === "") {
        titleError.textContent = "Title is required";
        return false;
    }

    titleError.textContent = "";
    return true;
}

title.addEventListener("input", () => {

    if (title.value.trim() !== "") {
        titleError.textContent = "";
    }

});

loadTasks();


// Add Task
taskForm.addEventListener("submit", async function (e) {

    e.preventDefault();

    if (!validateForm()) {
        return;
    }

    const task = {
        title: title.value.trim(),
        status: "Pending",
        priority: priority.value,
        due_date: dueDate.value,
        project_id: Number(projectId.value)
    };

    try {

        const response = await fetch(`${API}/tasks/`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(task)
        });

        // Check backend response
        if (!response.ok) {

            const errorData = await response.json();

            console.error("Add Task Error:", errorData);

            alert(
                "Task could not be created.\n\n" +
                "Status: " + response.status
            );

            return;
        }

        const createdTask = await response.json();

        console.log("Task Created:", createdTask);

        // Clear form
        taskForm.reset();

        // Reload task list
        await loadTasks();

    } catch (error) {

        console.error("Network Error:", error);

        alert("Unable to connect to the backend.");
    }
});



// Delete Task
async function deleteTask(id) {

    if (!confirm("Delete this task?")) {
        return;
    }

    await fetch(`${API}/tasks/${id}`, {
        method: "DELETE"
    });

    loadTasks();

}

//Complete Task
async function completeTask(task) {

    const updatedTask = {
        title: task.title,
        status: "Completed",
        priority: task.priority,
        due_date: task.due_date,
        project_id: task.project_id
    };

    await fetch(`${API}/tasks/${task.id}`, {
        method: "PUT",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(updatedTask)
    });

    loadTasks();
}

// Edit Task
async function editTask(task) {

    const newTitle = prompt("Edit Title", task.title);

    if (newTitle === null || newTitle.trim() === "") {
        return;
    }

    const updatedTask = {
        title: newTitle,
        status: task.status,
        priority: task.priority,
        due_date: task.due_date,
        project_id: task.project_id
    };

    await fetch(`${API}/tasks/${task.id}`, {
        method: "PUT",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(updatedTask)
    });

    loadTasks();

}


// ==========================
// AI QUICK ADD
// ==========================

console.log("AI QUICK ADD SCRIPT LOADED");

const quickDescription = document.getElementById("quickDescription");
const quickProjectId = document.getElementById("quickProjectId");
const quickAddBtn = document.getElementById("quickAddBtn");
const quickAddMessage = document.getElementById("quickAddMessage");

quickAddBtn.addEventListener("click", async () => {

    console.log("AI QUICK ADD BUTTON CLICKED");

    const description = quickDescription.value.trim();
    const projectIdValue = Number(quickProjectId.value);

    // Validate description
    if (!description) {
        quickAddMessage.textContent =
            "Please enter a task description.";
        return;
    }

    // Validate project ID
    if (!projectIdValue) {
        quickAddMessage.textContent =
            "Please enter Project ID.";
        return;
    }

    quickAddMessage.textContent = "✨ Creating task...";

    try {

        console.log("Sending request to AI QUICK ADD endpoint");

        const response = await fetch(`${API}/tasks/quick-add`, {
            method: "POST",

            headers: {
                "Content-Type": "application/json",
                "Accept": "application/json"
            },

            body: JSON.stringify({
                description: description,
                project_id: projectIdValue
            })
        });

        console.log("Response status:", response.status);

        // Backend error
        if (!response.ok) {

            let errorMessage = "Failed to create task.";

            try {
                const errorData = await response.json();

                console.error("Quick Add Error:", errorData);

                if (Array.isArray(errorData.detail)) {
                    errorMessage = errorData.detail
                        .map(error => error.msg)
                        .join(", ");
                } else if (errorData.detail) {
                    errorMessage = errorData.detail;
                }

            } catch (error) {
                console.error("Could not read error response:", error);
            }

            quickAddMessage.textContent =
                `❌ ${errorMessage}`;

            return;
        }

        // Successful response
        const task = await response.json();

        console.log("AI Task Created:", task);

        // Clear inputs
        quickDescription.value = "";
        quickProjectId.value = "";

        // Refresh task list
        await loadTasks();

        quickAddMessage.textContent =
            `✅ Task created successfully: ${task.title}`;

    } catch (error) {

        console.error("Quick Add Network Error:", error);

        quickAddMessage.textContent =
            "❌ Unable to connect to backend.";
    }
});




// ==========================
// SEARCH / FILTER
// ==========================

const searchStatus = document.getElementById("searchStatus");
const searchPriority = document.getElementById("searchPriority");
const searchBtn = document.getElementById("searchBtn");
const resetBtn = document.getElementById("resetBtn");

searchBtn.addEventListener("click", async () => {

    const response = await fetch(`${API}/tasks/`);
    const tasks = await response.json();

    const statusValue = searchStatus.value.trim().toLowerCase();
    const priorityValue = searchPriority.value.trim().toLowerCase();

    const filteredTasks = tasks.filter(task => {

        const statusMatch =
            !statusValue ||
            task.status.toLowerCase() === statusValue;

        const priorityMatch =
            !priorityValue ||
            task.priority.toLowerCase() === priorityValue;

        return statusMatch && priorityMatch;
    });

    renderTasks(filteredTasks);
});

resetBtn.addEventListener("click", async () => {

    searchStatus.value = "";
    searchPriority.value = "";

    await loadTasks();
});


// ==========================
// SORT BY DUE DATE
// ==========================

const sortAscBtn = document.getElementById("sortAscBtn");
const sortDescBtn = document.getElementById("sortDescBtn");

sortAscBtn.addEventListener("click", async () => {

    const response = await fetch(`${API}/tasks/`);
    const tasks = await response.json();

    tasks.sort((a, b) => {
        return String(a.due_date || "")
            .localeCompare(String(b.due_date || ""));
    });

    renderTasks(tasks);
});

sortDescBtn.addEventListener("click", async () => {

    const response = await fetch(`${API}/tasks/`);
    const tasks = await response.json();

    tasks.sort((a, b) => {
        return String(b.due_date || "")
            .localeCompare(String(a.due_date || ""));
    });

    renderTasks(tasks);
});

// ==========================
// TASK STATISTICS
// ==========================

const totalTasks = document.getElementById("totalTasks");
const completedTasks = document.getElementById("completedTasks");
const pendingTasks = document.getElementById("pendingTasks");

function updateStats(tasks) {

    totalTasks.textContent = tasks.length;

    completedTasks.textContent =
        tasks.filter(task =>
            task.status.toLowerCase() === "completed"
        ).length;

    pendingTasks.textContent =
        tasks.filter(task =>
            task.status.toLowerCase() === "pending"
        ).length;
}

function updateStatistics(tasks) {

    const total = tasks.length;

    const completed = tasks.filter(
        task => task.status.toLowerCase() === "completed"
    ).length;

    const pending = tasks.filter(
        task => task.status.toLowerCase() === "pending"
    ).length;

    const highPriority = tasks.filter(
        task => task.priority.toLowerCase() === "high"
    ).length;

    document.getElementById("totalTasks").textContent = total;
    document.getElementById("completedTasks").textContent = completed;
    document.getElementById("pendingTasks").textContent = pending;
    document.getElementById("highPriorityTasks").textContent = highPriority;
}