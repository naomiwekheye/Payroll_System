# GitHub Guide

This guide explains how to download the project, work on your assigned module, and submit your work.

---

## Step 1: Clone the Repository

Copy the repository link from GitHub.

### Windows

Open **Command Prompt** or **Git Bash**, then type:

```bash
git clone <repository-url>
```

### macOS

Open **Terminal**, then type:

```bash
git clone <repository-url>
```

---

## Step 2: Open the Project Folder

Type:

```bash
cd Payroll-Management-System
```

---

## Step 3: Switch to Your Assigned Branch

Type:

```bash
git branch
```

This shows your current branch.

Now switch to your assigned branch.

### Member 1

```bash
git checkout tax-module
```

### Member 2

```bash
git checkout nhif-module
```

### Member 3

```bash
git checkout nssf-module
```

### Member 4

```bash
git checkout housing-levy-module
```

### Member 5

```bash
git checkout payroll-module
```

---

## Step 4: Open the Project in VS Code

If you have VS Code installed, type:

```bash
code .
```

If that doesn't work, open VS Code manually and select **File → Open Folder**, then choose the project folder.

---

## Step 5: Complete Your Assigned Work

Only edit the files assigned to you.

When you're finished, save all your files.

---

## Step 6: Check Your Changes

Type:

```bash
git status
```

Git will show the files you changed.

---

## Step 7: Stage Your Changes

Type:

```bash
git add .
```

---

## Step 8: Commit Your Changes

Type:

```bash
git commit -m "Completed my assigned module"
```

You can also use a more specific message, for example:

```bash
git commit -m "Added tax calculation"
```

---

## Step 9: Push Your Changes

Replace `<your-branch>` with your assigned branch.

```bash
git push origin <your-branch>
```

Example:

```bash
git push origin tax-module
```

---

## Step 10: Create a Pull Request

1. Open the repository on GitHub.
2. Click **Pull requests**.
3. Click **New pull request**.
4. Select your branch.
5. Click **Create pull request**.
6. Add a short description of what you completed.
7. Click **Create pull request**.

The project maintainer will review your work before merging it into the `main` branch.

---

# Important Rules

- Only work on your assigned branch.
- Do not push directly to the `main` branch.
- Only edit the files assigned to you.
- Test your code before submitting.
- Ask for help if you get stuck.
  

