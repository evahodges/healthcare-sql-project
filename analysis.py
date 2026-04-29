import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect("/Users/evahodges/healthcare.db")
cursor = conn.cursor()

# Create Patients table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Patients (
    patient_id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,
    gender TEXT
)
""")

# Create Providers table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Providers (
    provider_id INTEGER PRIMARY KEY,
    name TEXT,
    specialty TEXT
)
""")

# Create Visits table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Visits (
    visit_id INTEGER PRIMARY KEY,
    patient_id INTEGER,
    provider_id INTEGER,
    visit_date TEXT,
    diagnosis TEXT,
    FOREIGN KEY(patient_id) REFERENCES Patients(patient_id),
    FOREIGN KEY(provider_id) REFERENCES Providers(provider_id)
)
""")

# Insert sample patients
cursor.executemany("""
INSERT OR IGNORE INTO Patients (patient_id, name, age, gender)
VALUES (?, ?, ?, ?)
""", [
    (1, "Ava Johnson", 34, "Female"),
    (2, "Marcus Lee", 58, "Male"),
    (3, "Nia Carter", 27, "Female"),
    (4, "James Wilson", 72, "Male"),
    (5, "Sophia Martinez", 45, "Female")
])

# Insert providers
cursor.executemany("""
INSERT OR IGNORE INTO Providers (provider_id, name, specialty)
VALUES (?, ?, ?)
""", [
    (1, "Dr. Patel", "Primary Care"),
    (2, "Dr. Nguyen", "Cardiology"),
    (3, "Dr. Brooks", "Behavioral Health")
])

# Insert visits
cursor.executemany("""
INSERT OR IGNORE INTO Visits (visit_id, patient_id, provider_id, visit_date, diagnosis)
VALUES (?, ?, ?, ?, ?)
""", [
    (1, 1, 1, "2024-01-10", "Flu"),
    (2, 2, 2, "2024-01-12", "Hypertension"),
    (3, 1, 1, "2024-02-01", "Checkup"),
    (4, 3, 3, "2024-02-10", "Anxiety"),
    (5, 4, 2, "2024-02-15", "Heart Disease"),
    (6, 5, 1, "2024-03-01", "Diabetes"),
    (7, 2, 2, "2024-03-05", "Follow-up"),
    (8, 3, 3, "2024-03-10", "Depression")
])

#Insert additional visits for more data
cursor.executemany("""
INSERT OR IGNORE INTO Visits (visit_id, patient_id, provider_id, visit_date, diagnosis)
VALUES (?, ?, ?, ?, ?)
""", [
    (9, 1, 1, "2024-03-15", "Flu"),
    (10, 2, 2, "2024-03-18", "Hypertension"),
    (11, 3, 3, "2024-03-20", "Depression"),
    (12, 1, 1, "2024-03-22", "Flu")
])

conn.commit()
print("Tables created successfully!")

#query = """
#SELECT p.name AS patient_name, v.visit_date, v.diagnosis, pr.name AS provider
#FROM Visits v
#JOIN Patients p ON v.patient_id = p.patient_id
#JOIN Providers pr ON v.provider_id = pr.provider_id
#"""

#df = pd.read_sql_query(query, conn)
#print(df)

# df_patients = pd.read_sql_query("SELECT * FROM Patients", conn)
# print(df_patients)

print("\n--- Provider Diagnosis Patterns ---")

query = """
SELECT pr.name AS provider, v.diagnosis, COUNT(*) as total_cases
FROM Visits v
JOIN Providers pr ON v.provider_id = pr.provider_id
GROUP BY pr.name, v.diagnosis
ORDER BY total_cases DESC
"""

df = pd.read_sql_query(query, conn)
print(df)




