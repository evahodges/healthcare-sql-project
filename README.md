# Healthcare SQL + Python Analysis Project

## Overview
This project demonstrates the design and analysis of a relational healthcare database using **SQLite, SQL, and Python (pandas)**.  
It simulates patient visit data and extracts insights on diagnosis trends and provider activity.

---

## Objectives
- Design a normalized relational database
- Practice SQL queries (JOIN, GROUP BY, aggregation)
- Analyze healthcare data using Python and pandas
- Identify patterns in diagnoses and provider behavior

---

## Tech Stack
- Python
- SQLite
- Pandas
- SQL

---

## Database Structure

### Tables:
- Patients (patient_id, name, age, gender)
- Providers (provider_id, name, specialty)
- Visits (visit_id, patient_id, provider_id, visit_date, diagnosis)

---

## Key Analysis Performed

### 1. Patient Visit Overview
- Combined tables using JOINs to show full visit details

### 2. Diagnosis Frequency
- Used GROUP BY and COUNT(*) to find most common diagnoses

### 3. Provider Insights
- Analyzed which providers handle which types of conditions

---

## Example Insights
- Flu was the most frequent diagnosis
- Providers showed patterns (mental health vs chronic conditions)

---

## Files
- analysis.py
- healthcae.db

- ## Author
- Eva Hodges
