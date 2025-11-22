# User Data Cleaning Pipeline (Python ETL)

This project is a small, practical example of an ETL (Extract–Transform–Load) workflow using Python.  
It takes raw JSON data, cleans and standardizes it, and produces a structured output file that is easier to analyze or use in downstream processes.

---

## Overview

The pipeline processes two JSON datasets:

- `users.json` — contains raw user information  
- `pages.json` — contains page IDs and names  

The goal is to clean the user records, remove invalid or duplicate values, and replace `liked_pages` IDs with their corresponding page names.  
The final cleaned dataset is saved as a new JSON file.

---

## Features

- Load raw JSON data  
- Remove users with missing or invalid fields  
- Fix whitespace and inconsistent formatting  
- Remove duplicate user attributes  
- Map page IDs to page names  
- Sort user data for cleaner output  
- Generate a processed JSON file  

---

## Project Structure

```
project/
│
├── data/
│   ├── users.json
│   ├── pages.json
│   └── output_cleaned.json ← Generated after running pipeline
│
├── pipeline/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
│
└── main.py

```
##  How to Run the Project

Follow these steps to execute the ETL pipeline:

1. Ensure you have **Python 3.8+** installed.

2. Clone or download this project:
```git clone <your_repository_url>```
```cd data_pipeline_project```

3. Run the main script:
```python main.py```

4. After execution, the cleaned output file will be generated at:
```data/output_cleaned.json```

5. You can now open the output JSON to inspect the cleaned and transformed data.


---

## Purpose

This project demonstrates:

- Basic ETL concepts  
- JSON data cleaning  
- Mapping and transformation logic  
- Modular code organization (extract / transform / load)  

---

## Author

**Ankush Bhonde**
