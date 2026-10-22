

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


---------------------------- 2 WEEK (19 to 23 Oct) -------------------------

## Day 2 — Python Modules and Data Modeling

Date: 20 October 2026  
Day: Tuesday  
Status: Completed

##  Steps Completed

1. Created `contact.py` as a separate Python module.
2. Created the `Contact` class using `__init__()`.
3. Stored contact information using `name`, `phone`, and `email` attributes.
4. Imported the `Contact` class into `day2.py`.
5. Created two contact objects: Chandra and Rahul.
6. Implemented the `display()` method to display contact details.
7. Implemented the `get_details()` method to return formatted contact information.
8. Implemented the `update_phone()` method to update a contact's phone number.
9. Added phone-number validation using `isdigit()` and `len()`.
10. Tested a valid 10-digit phone number successfully.
11. Tested an invalid phone number containing fewer than 10 digits.
12. Tested an invalid phone number containing letters.
13. Confirmed that invalid phone-number updates do not change the existing number.
14. Ran `day2.py` successfully and verified the output.

### Verification Commands

powershell:-

```powershell
              .\.venv\Scripts\python.exe ".\2 WEEK (19-23)\day2.py"


### Result

- Python module and `Contact` class created successfully.
- Practised classes, objects, attributes, and methods.
- Successfully imported a class from another Python file.
- Created and displayed multiple contact objects.
- Updated contact information using an instance method.
- Phone-number validation passed all three manual test cases.
- Existing phone numbers remained unchanged after invalid updates.
- Program executed successfully without errors.




