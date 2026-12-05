# STSMS Simple Demo

A small desktop demonstration of a Student Task and Submission Management System.

## Requirements
- Windows, macOS, or Linux with Python 3 installed.
- No third-party Python packages.
- Tkinter (usually included with standard Python installations).

## Run
1. Extract the ZIP file.
2. Open the extracted `STSMS_Simple_Demo` folder in VS Code.
3. Open Terminal > New Terminal.
4. Run:

   ```bash
   python main.py
   ```

   On some Windows installations, use `py main.py`.

## Demo accounts
- Teacher: `teacher` / `teacher123`
- Student: `student` / `student123`

## How to demo
1. Sign in as Teacher and create a task.
2. Log out and sign in as Student.
3. Select the task ID, enter a work/file name, and submit.
4. Log out and sign in as Teacher.
5. Open Review Submissions, select the student's submission, and save feedback.
6. Sign in as Student again to see the updated status and feedback.

## Data storage
The `data` folder contains:
- `users.csv`
- `tasks.csv`
- `submissions.csv`

These are CSV spreadsheet files. Microsoft Excel can open and edit them. The application reads and writes these files directly, so no database server or API is needed.

**Important:** This is a classroom/demo prototype. The submission field records a work/file name only; it does not upload actual files. Passwords are plain text for demonstration only. Do not use this prototype with real student information.

## Suggested developer workflow
Use this prototype to understand the basic screens and workflow. Developers can separately build the frontend, backend, and database modules in their assigned Git branches.
