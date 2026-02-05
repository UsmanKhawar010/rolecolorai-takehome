# RoleColorAI Take-Home Assignment

A lightweight prototype that analyzes resume text using a RoleColor framework and generates a RoleColor score distribution based on keyword matching.

## Installation & Setup

### 1. Create a virtual environment
```bash
python -m venv venv
```

### 2. Activate the virtual environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

## Usage

Run the program:
```bash
python main.py
```

The application reads resume content from `sample_resume.txt` and outputs a RoleColor score distribution based on keyword analysis.

## Project Notes

- Resume input is sourced from `sample_resume.txt`
- RoleColor scores are computed using keyword matching
- This is a prototype implementation for demonstration purposes

## Requirements

- Python 3.10
- Dependencies listed in `requirements.txt`