# 📝 tt (Task Tracker CLI)

**tt** is a minimalist, lightning-fast command-line interface tool designed to manage your daily tasks without ever leaving your terminal.

This project was built as part of the [roadmap.sh/projects/task-tracker](https://roadmap.sh/projects/task-tracker) challenge.

---

## 🚀 Installation

### Prerequisites
* **Python 3.8+**
* **Git**

### Setup
Run the following commands to clone the repository and install the tool locally:

```bash
# Clone the repository
git clone [https://github.com/Jakubowsky97/Task-Tracker-CLI](https://github.com/Jakubowsky97/Task-Tracker-CLI)
cd Task-Tracker-CLI

# Create and activate a virtual environment
python -m venv .venv
# On Windows:
.\.venv\Scripts\Activate.ps1
# On Mac/Linux:
source .venv/bin/activate

# Install the package locally
pip install .
```

## 🛠️ Usage

Once installed, you can use the `tt` command from anywhere in your terminal.

### Basic Commands

| Command | Arguments | Description |
| :--- | :--- | :--- |
| `add` | `[description]` | Add a new task to your list |
| `update` | `[id] [new_description]` | Update the description of an existing task |
| `delete` | `[id]` | Remove a task by its ID |
| `list` | `[status]` | List tasks (see filtering below) |

### Managing Status

Keep track of your progress by updating task states:
* `tt mark-as-in-progress [id]` — Set task status to **In Progress**
* `tt mark-as-done [id]` — Set task status to **Done**

### Filtering Tasks

The `list` command allows you to view specific subsets of your tasks:
* `tt list all` — Show every task in the database.
* `tt list todo` — Show only tasks that haven't been started.
* `tt list in-progress` — Show tasks currently being worked on.
* `tt list done` — Show completed tasks.

---

## 📂 Data Storage
Your tasks are automatically persisted in a `tasks.json` file. This ensures your data remains safe even after closing the terminal or restarting your computer.

---

## 📜 License
This project is open-source and available under the MIT License.