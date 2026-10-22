

---------------------------- 2 WEEK (19 to 23 Oct) -------------------------

## Day 1 — Setup and Environment Verification

Date: 19 October 2026  
Day: Monday  
Status: Completed

### Steps Completed

1. Checked Python version: `3.13.14`.
2. Created the `.venv` virtual environment.
3. Verified pip version: `26.1.2`.
4. Confirmed Python runs successfully inside `.venv`.
5. Verified `.venv` is ignored by Git.
6. Checked Git version: `2.56.0.windows.2`.
7. Reviewed `.gitignore` rules.
8. Ran the Day 2 Python basics script successfully.

### Verification Commands

powershell:-

python --version
git --version
.\.venv\Scripts\python.exe -m pip --version
.\.venv\Scripts\python.exe -c "import sys; print(sys.executable)"
.\.venv\Scripts\python.exe -c "print('Environment check: PASS')"
git check-ignore .venv
git status


### Result

- Python environment verified successfully.
- Git and `.gitignore` checked.
- Python basics script ran successfully.
- Virtual environment works without PowerShell activation.


---------------------------- Day 2 (19 to 23 Oct) -------------------------


