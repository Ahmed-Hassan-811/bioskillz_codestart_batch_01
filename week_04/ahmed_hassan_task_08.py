# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 08: Git & GitHub (Session 08)
# ============================================================
#
#  Name            : Ahmed Hassan
#  GitHub username : Ahmed-Hassan-811
#  Date            : 13-Dec-2026
#
#  ⚠ BEFORE YOU START
#  Practise the Session 08 examples and the Week 4 Reference Guide
#  first. Try every question yourself before asking for
#  help. Errors are part of learning!
#
#  HOW TO SUBMIT
#  1. Write your code under each question in this file.
#  2. Run the file in VS Code and make sure it works.
#  3. Rename it to:  yourname_task_08.py   (no spaces)
#                    e.g. ali_raza_task_08.py
#  4. Upload it to your GitHub repository.
#  5. Submit your GitHub link as instructed by the team.
#
#  DEADLINE: Friday, 11 December 2026, 9:00 PM (PKT)
#
#  TIP: Code shown inside comments (lines starting with #) does
#  not run. To test it, copy it below and remove the #.
# ============================================================
#
#  📂 WHAT YOU NEED
#  Git installed (check with: git --version) and a free GitHub
#  account. Most of this task happens in the TERMINAL and on
#  GitHub. In this file, you answer questions and paste what
#  you did into the variables below, so the file still runs.
#
#  This is the LAST task file. After this, your repo should
#  hold task 01 to task 08, a README.md and a .gitignore.
# ============================================================

# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Put the commands in order, then predict
# ------------------------------------------------------------
# You just finished task_08.py. Put these in the right order:
#   A) git push
#   B) git add task_08.py
#   C) git status
#   D) git commit -m "Add task 08"

ex1_order = "C, B, D, A"         # e.g. "A, B, C, D"

# Predict:
# 1. What does git status say right after git init in a
#    folder with 2 files?
# 2. You commit but don't push. Is the change on GitHub?
# 3. What does the dot mean in git add . ?

ex1_answer_1 = "On branch main, No commits yet, and lists the 2 files under Untracked files."
ex1_answer_2 = "No, git commit only saves the snapshot locally; you must run git push to upload it to GitHub."
ex1_answer_3 = "The dot (.) represents the current directory, staging all new and modified files in the folder."

# ------------------------------------------------------------
# Exercise 2: What went wrong?
# ------------------------------------------------------------
# For each error, write WHY it happened and the command that
# fixes it.
#
# Error 1:  $ git commit -m "Add task"
#           Author identity unknown
#
# Error 2:  $ git push -u origin main
#           error: src refspec main does not match any
#
# Error 3:  $ git add .
#           fatal: not a git repository
#
# Error 4:  $ git push
#           ! [rejected] main -> main (fetch first)

ex2_error_1 = "Git does not know your name or email yet. Fix: git config --global user.name \"Ahmed Hassan\" and git config --global user.email \"your_email@example.com\""

# git config --global user.name "User Name"
# git config --global user.email "your_email@example.com"

ex2_error_2 = "No commits exist yet on the local branch (or branch is named master). Fix: git add . && git commit -m \"Initial commit\" && git branch -M main"

# git add . && git commit -m "Initial commit" && git branch -M main

ex2_error_3 = "Git has not been initialized in this folder yet. Fix: git init"

# git init

ex2_error_4 = "GitHub has commits that your local repo doesn't have (e.g. a README created online). Fix: git pull origin main --rebase"

# git pull origin main --rebase

# ------------------------------------------------------------
# Exercise 3: Build your repo (done live in the session)
# ------------------------------------------------------------
# Follow the "Build together" steps from the slides:
#   git init -> git add . -> git commit -m "..." ->
#   git remote add origin <URL> -> git branch -M main ->
#   git push -u origin main
# Then paste your repo link here.

repo_link = "https://github.com/Ahmed-Hassan-811/bioskillz_codestart_batch_01"          # e.g. "https://github.com/ali-raza/bioskillz-codestart"


# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: Push everything
# ------------------------------------------------------------
# Make sure task_01 to task_08 are ALL in your repo, pushed
# with git (not only uploaded on the website).
# List the file names you can see on your GitHub repo page.

t1_files_in_repo = [
"week-03/session_05/dictionaries_in_python.py"
"week-03/session_05/sets_in_python.py"
"week-03/session_06/practice_file.py"
"week_04/01_NumPy.ipynb"
"week_04/02_pandas.ipynb"
"week_04/CodeStart_Session07_Pandas_Update.pptx"
"week_04/CodeStart_Session08_Student.pptx"
"week_04/CodeStart_Week_4_Reference_Guide.pdf"
"week_04/ahmed_hassan_task_07.py"
"week _04/students.csv"
"week_04/task_08.py"
]


# ------------------------------------------------------------
# Task 2: README.md
# ------------------------------------------------------------
# Create README.md in your repo with:
#   - a title (# ...)
#   - one line about CodeStart and who you are
#   - a list of your tasks (- Task 01: ...)
#   - one link (your LinkedIn or the BioSkillz website)
# Commit and push it, then check that GitHub shows it under
# your files. Paste the FIRST line of your README here.

t2_readme_title = "# BioSkillz CodeStart — Python Foundations"

# ------------------------------------------------------------
# Task 3: Your history
# ------------------------------------------------------------
# Make at least 3 commits with CLEAR messages (start with a
# verb: Add, Fix, Update). Then run:
#     git log --oneline
# and paste the output between the triple quotes.

t3_git_log = """
2ea17c5 (HEAD -> main, origin/main, origin/HEAD) Add file via upload
c7f156e Rename task_07.py to ahmed_hassan_task_07.py
99dd0f9 update and rename task_06.py to ahmed_hassan_task_06.py
"""


# ------------------------------------------------------------
# Task 4: .gitignore
# ------------------------------------------------------------
# Add a .gitignore file to your repo that skips at least:
#     __pycache__/
#     .venv/
# Commit and push it. Paste its contents here.

t4_gitignore = """
__pycache__/
.venv/
*.pyc
.DS_Store
"""


# ------------------------------------------------------------
# Task 5: Clone test
# ------------------------------------------------------------
# 1. Clone your repo into a NEW folder:
#        git clone <your repo URL>
# 2. Edit any file in the cloned copy (e.g. add a line to
#    README.md).
# 3. git add, git commit, git push from the cloned folder.
# 4. Check the change on GitHub.
# Write the exact commands you used, one per line.

t5_commands = """
git clone https://github.com/Ahmed-Hassan-811/bioskillz-codestart.git
cd bioskillz-codestart
echo "Tested clone workflow" >> README.md
git add README.md
git commit -m "Update README from cloned repo"
git push
"""


# ------------------------------------------------------------
# Summary: run this file to check your answers are filled in
# ------------------------------------------------------------
answers = {
    "Exercise 1 order": ex1_order,
    "Repo link": repo_link,
    "README title": t2_readme_title,
    "Git log": t3_git_log.strip(),
    ".gitignore": t4_gitignore.strip(),
    "Clone commands": t5_commands.strip(),
}

for label, value in answers.items():
    status = "done" if value else "MISSING"
    print(f"{label:<18} {status}")

print("Task files listed:", len(t1_files_in_repo), "of 8")