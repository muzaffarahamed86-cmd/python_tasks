# Copilot Instructions for AI Agents

## Project Overview
This project is a simple command-line library management tool written in Python. It allows users to add books, view all books, and search for books by title. All logic is contained in `test.py`.

## Key Files and Structure
- `test.py`: Main script containing all logic (menu, input handling, and book storage).
- `ahamed/`: Python virtual environment directory (do not edit or add code here).

## Major Components & Data Flow
- **Book Storage**: Books are stored in a global dictionary (`library`) with book titles as keys and author names as values.
- **User Interaction**: The script uses a text-based menu loop for user actions (add, view, search, exit).
- **Functions**: All user actions are implemented as top-level functions (`add_book`, `view_books`, `search_book`).
- **No persistent storage**: All data is in-memory; restarting the script clears the library.

## Developer Workflows
- **Run the app**: Activate the virtual environment in `ahamed/` and run `python test.py`.
- **No build or test scripts**: There are no automated tests or build steps.
- **No external dependencies**: The script uses only Python standard library features.

## Project-Specific Conventions
- All user-facing strings are in English and printed directly to the console.
- The menu loop and function names are simple and descriptive.
- All code is in a single file; do not split logic into modules unless requirements change.
- Do not add persistent storage or database logic unless explicitly requested.

## Examples
- To add a book: select menu option 1, enter title and author when prompted.
- To view books: select menu option 2.
- To search: select menu option 3 and enter the title.

## Integration Points
- None. This is a standalone script with no external APIs or services.

## Do Not Modify
- Do not edit or add files in the `ahamed/` directory (virtual environment).
- Do not introduce third-party dependencies unless requested.

---
For more details, see `test.py`.
