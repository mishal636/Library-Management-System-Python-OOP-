<div align="center">

<img src="library_banner.svg" alt="Library System Banner" width="100%">

<br>

**A robust, console-based Library Management System engineered with Python OOP.**

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](#)
[![OOP](https://img.shields.io/badge/Architecture-OOP-4B5563?style=for-the-badge&logo=gitbook&logoColor=white)](#)
[![Regex](https://img.shields.io/badge/Validation-Regex-059669?style=for-the-badge&logo=regular-expressions&logoColor=white)](#)
[![Terminal](https://img.shields.io/badge/CLI-Terminal-0f172a?style=for-the-badge&logo=gnome-terminal&logoColor=white)](#)

*Demonstrating core backend fundamentals: Abstract Classes, Exception Handling, Serialization, and modular code architecture.*

</div>

<br>

# Library Management System

A console library system written in Python for an OOP course. It needs only the standard library.

## Run it

```bash
git clone https://github.com/mishal636/Library-Management-System-Python-OOP-.git
cd Library-Management-System-Python-OOP-
python main.py
```

Run the tests with `python -m unittest`.

## What it does

- **Books:** add a book with a 13-digit ISBN, refuse duplicates, search by title or author
- **Users:** students can borrow 3 books, staff 5
- **Loans:** borrow and return, with a clear message when a book is out or a limit is reached
- **Save and load:** keep the whole library in a file

## What it shows

| Idea | Where |
|---|---|
| Inheritance and an abstract base class | `LibraryUser`, `Student`, `Staff` |
| Custom exceptions | Invalid ISBN, duplicate book, borrow limit |
| Input validation with regex | ISBN, email, UAE phone number |
| Saving objects | `pickle` |

Only load files you saved yourself. A `pickle` file can run code when it is opened, so a real system should use JSON or a database.

## Files

```
library.py        Books, users and the library
main.py           Menu
test_library.py   Tests
```
