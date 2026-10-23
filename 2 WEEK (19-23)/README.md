# Week 2 — Python Training (19–23 October 2026)

---

## Day 1 — Setup and Environment Verification

Date: 19 October 2026  
Day: Monday  
Status: Completed

## Steps Completed

1. Checked Python version: `3.13.14`.
2. Created the `.venv` virtual environment.
3. Verified pip version: `26.1.2`.
4. Confirmed Python runs successfully inside `.venv`.
5. Verified `.venv` is ignored by Git.
6. Checked Git version: `2.56.0.windows.2`.
7. Reviewed `.gitignore` rules.
8. Ran the Python basics script successfully.

## Verification Commands

powershell
- python --version
- git --version
- .\.venv\Scripts\python.exe -m pip --version
- .\.venv\Scripts\python.exe -c "import sys; print(sys.executable)"
- .\.venv\Scripts\python.exe -c "print('Environment check: PASS')"
- git check-ignore .venv
- git status


## Result

- Python environment verified successfully.
- Git and `.gitignore` checked.
- Python basics script ran successfully.
- Virtual environment works without PowerShell activation.

---

## Day 2 — Python Modules and Data Modeling

Date: 20 October 2026  
Day: Tuesday  
Status: Completed

## Steps Completed

1. Created `contact.py` as a separate Python module.
2. Created the `Contact` class using `__init__()`.
3. Stored contact information using `name`, `phone`, and `email` attributes.
4. Imported the `Contact` class into `day2.py`.
5. Created two contact objects: Chandra and Rahul.
6. Implemented `display()` to display contact details.
7. Implemented `get_details()` to return formatted contact information.
8. Implemented `update_phone()` to update a contact's phone number.
9. Added phone-number validation using `isdigit()` and `len()`.
10. Tested a valid 10-digit phone number.
11. Tested a phone number containing fewer than 10 digits.
12. Tested a phone number containing letters.
13. Confirmed invalid updates do not change the existing phone number.
14. Ran `day2.py` successfully and verified the output.

## Verification Command

powershell
              .\.venv\Scripts\python.exe ".\2 WEEK (19-23)\day2.py"


## Result

- Python module and `Contact` class created successfully.
- Practised classes, objects, attributes, and methods.
- Successfully imported a class from another Python file.
- Created and displayed multiple contact objects.
- Updated contact information using an instance method.
- Phone-number validation passed all three manual test cases.
- Existing phone numbers remained unchanged after invalid updates.
- Program executed successfully without errors.

---

## Day 3 — Exception Handling, Validation and JSON Persistence

Date: 21 October 2026  
Day: Wednesday  
Status: Completed

## Steps Completed

1. Practised exception handling using `try` and `except`.
2. Learned how to handle file-reading errors.
3. Created and loaded contact data from a JSON file using `json.load()`.
4. Added new contacts to a list of dictionaries.
5. Saved updated contact data using `json.dump()` with readable formatting.
6. Validated phone numbers to ensure they contain exactly 10 digits.
7. Added basic email validation to check for an `@` symbol and a dot in the domain part.
8. Prevented contacts with invalid phone numbers or email addresses from being saved.
9. Handled missing files using `FileNotFoundError`.
10. Handled invalid JSON using `json.JSONDecodeError`.
11. Tested the program with valid and invalid input.

## Verification Command

powershell
             .\.venv\Scripts\python.exe ".\Day 5 - Mini Project\Day 3-Exception Handling\day3(21).py"


## Result

- Practised exception handling and input validation.
- Read and wrote contact records using JSON.
- Added valid contacts to the existing JSON data.
- Tested invalid phone numbers and email addresses.
- Verified that invalid input was rejected.
- Ran the program successfully.


---

## Day 4 — Automated Testing with Pytest

Date: 22 October 2026  
Day: Thursday  
Status: Completed

## Steps Completed

1. Installed Pytest in the `.venv` virtual environment.
2. Created `test_contact.py` to test the `Contact` class.
3. Tested contact creation and attributes.
4. Tested the `get_details()` method.
5. Tested the `display()` method.
6. Tested valid phone-number updates.
7. Tested invalid phone numbers, including numbers that are too short or too long.
8. Tested phone numbers containing letters, spaces, special characters, and empty input.
9. Ran all 14 automated tests successfully.

## Verification Command

powershell
           .\.venv\Scripts\python.exe -m pytest "2 WEEK (19-23)/Day 4 - Pytest Testing/test_contact.py" -v

## Result

- Pytest executed successfully.
- All 14 tests passed.
- Contact creation, display, and detail formatting were verified.
- Valid phone-number updates worked correctly.
- Invalid phone-number updates were rejected without changing the existing phone number.
- Automated testing completed successfully.


---

## Day 5 — Mini Project: Contact Manager

Date: 23 October 2026  
Day: Friday  
Status: Completed

## Steps Completed

1. Created `day5(23).py` for the Week 2 mini-project.
2. Reused the existing Contact Manager project structure.
3. Implemented functionality to add new contacts.
4. Implemented functionality to view saved contacts.
5. Stored contact details in `contacts.json` using JSON.
6. Loaded saved contacts when the program starts.
7. Added validation to prevent empty contact names.
8. Validated phone numbers to require exactly 10 digits.
9. Added basic email validation.
10. Handled missing or invalid JSON files.
11. Handled errors when saving contacts.
12. Created `test_day5.py` using Python's built-in `unittest` framework.
13. Tested successful contact creation and invalid inputs.
14. Tested save failures and empty contact lists.
15. Ran all 8 automated tests successfully.

## Verification Command

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s "2 WEEK (19-23)/Day5 -mini project(23)" -p "test_day5.py" -v
```

## Result

- Contact Manager executed successfully.
- Contacts were added and displayed correctly.
- Contact details were saved to `contacts.json`.
- Saved contacts remained available after restarting the program.
- Invalid names, phone numbers, and email addresses were rejected.
- Save failures were handled without leaving an invalid contact in the list.
- All 8 unit tests passed.
- Week 2 Day 5 mini-project testing completed successfully.
