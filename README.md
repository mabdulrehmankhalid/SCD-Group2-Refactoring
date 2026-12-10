
# Trip Service - Group 2

## Project Overview
This project focuses on refactoring legacy Python code using software engineering best practices while preserving existing functionality.

## Objectives
- Identify code smells in legacy code.
- Apply suitable refactoring techniques.
- Create characterization tests.
- Use GitHub branches and Pull Requests for version control.

## Technologies
- Python
- Git and GitHub
- Unit Testing
- UML

## Project Structure
```text
SCD-Group2-Refactoring/
├── python/
│   ├── tripservice.py
│   ├── tripservice_original.py
│   └── test_tripservice.py
├── docs/
│   ├── baseline-analysis.md
│   └── class-diagram.md
├── CHANGELOG.md
└── README.md
```

## Refactoring Techniques
1. Fix incorrect list operations.
2. Standardize friend collection and add getFriends().
3. Introduce dependency injection.
4. Replace nested conditionals with guard clauses.

## Running Tests
Navigate to the python directory and run:

```bash
python -m unittest -v test_tripservice.py
```

## Group
Group 2

## Version
1.0.0
