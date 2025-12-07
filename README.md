# Quick GUI Python Project

## Overview

This repository provides a minimal boilerplate for creating a simple graphical application using Python and PySimpleGUI. The main goal is to validate that the environment is correctly configured, the window opens without errors, and the application closes properly. This helps determine how easy it is to build, plan, and manage GUI elements before choosing a final stack.

## Requirements

* Python 3.10 or higher
* pip installed
* Terminal access (PowerShell or CMD on Windows)

## Project Structure

* quick-gui-py/

  * .venv/
  * app.py
  * README.md
  * .gitignore

## Setup Instructions

1. Create and enter the project directory:

```
mkdir quick-gui-py
cd quick-gui-py
```

2. Create a virtual environment:

```
python -m venv .venv
```

3. Activate the virtual environment:

* PowerShell:

```
.venv\Scripts\Activate.ps1
```

* CMD:

```
.venv\Scripts\activate.bat
```

4. Upgrade pip and install dependencies:

```
pip install --upgrade pip
pip install PySimpleGUI
```

5. Create the file app.py and add the window boilerplate code.

## How To Run

With the virtual environment active, run:

```
python app.py
```

Expected behavior:

* A window titled "Quick GUI (PySimpleGUI)" should open.
* The window should contain text and simple buttons.
* The application should close when the user clicks a button or closes the window.

## Suggested .gitignore

```
.venv/
__pycache__/
*.pyc
instance/
.env
.env.*
.DS_Store
```

## Basic Tests

* Confirm that `python app.py` opens the window.
* Confirm that closing actions terminate the Python process.
* If the window fails to open, verify the Python version and whether the virtual environment is active.

## Optional Packaging

You can package the project into an executable using PyInstaller:

```
pip install pyinstaller
pyinstaller --onefile app.py
```

The executable will be generated in the `dist/` directory.

## Next Steps

* Add more window elements or layout tests.
* Add automation scripts for environment setup.
* Add unit tests for non-GUI logic.
