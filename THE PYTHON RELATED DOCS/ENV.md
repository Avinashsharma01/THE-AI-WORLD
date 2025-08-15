Great! Setting up a **virtual environment in VS Code** is straightforward. Here's a step-by-step guide:

---

## ✅ How to Set Up and Use a Virtual Environment in **VS Code**

### 🔧 **1. Prerequisites**

-   Make sure **Python is installed** on your system.
-   Make sure **VS Code has the Python extension** installed.
    (You can find it in the Extensions sidebar: search for **"Python" by Microsoft**)

---

### 📁 **2. Create a Virtual Environment**

1. **Open your project folder in VS Code**.

2. Open a terminal in VS Code:

    - Shortcut: \`Ctrl + \`\` (backtick)
    - Or from menu: **Terminal → New Terminal**

3. Run the following in the terminal:

```bash
python -m venv env
```

This creates a folder called `env/` in your project directory.

---

### 🚀 **3. Activate the Virtual Environment**

-   **On Windows:**

```bash
.\env\Scripts\activate
```

-   **On macOS/Linux:**

```bash
source env/bin/activate
```

After activation, your terminal prompt will change to show the virtual environment name (e.g., `(env)`).

---

### 🧠 **4. Install Packages (Inside the Virtual Env)**

Now you can install packages using pip, and they’ll go into `env/`, not globally:

```bash
pip install requests
```

---

### ⚙️ **5. VS Code: Set Interpreter to Use Virtual Env**

1. Press `Ctrl + Shift + P` to open the **Command Palette**
2. Search for **"Python: Select Interpreter"**
3. Select the one that points to your `env`, like:

```
.venv\Scripts\python.exe
```

or

```
./env/bin/python
```

✅ Now VS Code will run/debug your code using the virtual environment!

---

### 📌 Optional: Prevent Committing `env` to Git

If you’re using Git, add this to your `.gitignore`:

```
env/
```

---

Would you like a ready-to-use setup script or help creating a `requirements.txt` file for reproducibility?
