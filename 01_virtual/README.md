# 01 - Python Virtual Environments

This folder documents my learning and practice with Python virtual environments through my Udemy course.

## Topics

- Understanding Python virtual environments.
- Why virtual environments are useful.
- Creating a virtual environment.
- Activating and deactivating virtual environments.
- Installing packages inside a virtual environment.
- Managing project dependencies.

## Why Virtual Environments?

Virtual environments help keep project dependencies isolated, allowing different Python projects to use different package versions without interfering with each other.

## Common Commands

### Create a virtual environment

```bash
python -m venv .venv
```

### Activate on Windows (PowerShell)

```powershell
.venv\Scripts\Activate.ps1
```

### Deactivate

```bash
deactivate
```

### Install a package

```bash
pip install package_name
```

### Check installed packages

```bash
pip list
```

## Learning Goal

Understand how to create and manage isolated Python environments for future Python development and Agentic AI projects.

Learning step by step! 🐍
