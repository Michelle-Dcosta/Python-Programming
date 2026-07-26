# Python

A beginner-friendly collection of core Python concepts, file handling,
object-oriented programming, and a first taste of data analysis /
machine learning with NumPy, pandas, and scikit-learn.

Every file has been organized with a clear name, a docstring at the
top explaining the concept, and inline comments explaining *why* the
code does what it does (not just what it does) - so you can read this
repo top to bottom as a mini-course, or jump straight to the topic you
need.

All scripts have been run and verified to produce correct output.

## Folder structure

```
01_basics/                  Variables, data types, arithmetic, loops, patterns
02_functions/                Functions, *args, lambda, recursion (palindrome)
03_data_structures/          Lists, tuples, sets, list comprehension, dictionaries
04_file_handling/             Reading/writing text files and CSV files
05_exception_handling/        try / except / finally
06_modules/                   Splitting code across files and importing it
07_oop/                       Object-Oriented Programming (see below)
08_numpy_pandas/              NumPy arrays and pandas Series/DataFrame basics
09_machine_learning/          Linear & Logistic Regression with scikit-learn
data/                         CSV files used by the examples above
```

## Object-Oriented Programming (`07_oop/`)

This folder is organized as a step-by-step progression - read the files
in this order:

1. **`01_classes_and_objects.py`** - what a class, object, and constructor
   (`__init__`) are; member variables vs. attributes created with `self`.
2. **`02_encapsulation_public_private.py`** - public vs. private attributes
   (`self.x` vs `self.__x`), and why Python "name-mangles" private ones.
3. **`03_private_methods.py`** - private *methods*, and calling them only
   from inside the class.
4. **`04_inheritance_basics.py`** - a subclass automatically reusing a
   parent class's methods.
5. **`05_inheritance_super.py`** - using `super()` to call the parent's
   `__init__`/methods explicitly when the subclass overrides them.
6. **`06_polymorphism.py`** - the same function/method behaving
   differently depending on the object or data type it's used with.

## How to run

Each file can be run directly:

```bash
cd 07_oop
python3 01_classes_and_objects.py
```

Files under `04_file_handling/`, `06_modules/`, `08_numpy_pandas/`, and
`09_machine_learning/` read files using relative paths like
`../data/students.csv`, so run them from *inside* their own folder
(as shown above), not from the repo root.

## Setup

Some examples (folders `08_numpy_pandas/` and `09_machine_learning/`)
require a few extra packages. Install them with:

```bash
pip install -r requirements.txt
```

The rest of the repo (`01_basics/` through `07_oop/`) uses only
Python's standard library - no installation needed.

## Data files (`data/`)

| File               | Used by                                              |
|--------------------|-------------------------------------------------------|
| `students.csv`     | `04_file_handling/02_csv_read_write.py`               |
| `employees.csv`    | `08_numpy_pandas/03_data_cleaning_and_linear_regression.py` |
| `salary_data.csv`  | `09_machine_learning/01_linear_regression_salary_prediction.py` |
| `diabetes.csv`     | `09_machine_learning/02_logistic_regression_diabetes.py` |
| `real_estate.csv`  | `09_machine_learning/03_practice_real_estate_regression.py` |
