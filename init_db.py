"""
Previous Year Question Paper Portal - Database Setup (init_db.py)
-----------------------------------------------------------------
This script initializes the SQLite database for the project.
It creates the 'papers' table and populates it with some initial sample data.

How to Run:
    In your terminal, run:
    python init_db.py
"""

import sqlite3
import os

def initialize_database():
    database_name = 'database.db'
    
    print(f"Connecting to database: {database_name}...")
    # sqlite3.connect will automatically create the database.db file if it does not exist
    connection = sqlite3.connect(database_name)
    
    # Create a cursor object to execute SQL commands
    cursor = connection.cursor()
    
    # Define and execute the SQL query to create the table
    print("Creating 'papers' table if it doesn't exist...")
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS papers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject TEXT NOT NULL,
            semester INTEGER NOT NULL,
            year INTEGER NOT NULL,
            filename TEXT NOT NULL
        )
    ''')
    
    # Let's insert some initial papers to show in our portal right away
    # We first check if the table is already populated to avoid duplicate entries
    cursor.execute('SELECT COUNT(*) FROM papers')
    record_count = cursor.fetchone()[0]
    
    if record_count == 0:
        print("Inserting sample exam papers into database...")
        
        # Sample data list of tuples: (subject, semester, year, filename)
        sample_papers = [
            ('Data Structures and Algorithms', 3, 2023, 'Data_Structures_and_Algorithms_Sem3_2023.pdf'),
            ('Database Management Systems', 4, 2022, 'Database_Management_Systems_Sem4_2022.pdf'),
            ('Computer Networks', 5, 2023, 'Computer_Networks_Sem5_2023.pdf'),
            ('Operating Systems', 4, 2021, 'Operating_Systems_Sem4_2021.pdf'),
            ('Object Oriented Programming', 3, 2022, 'Object_Oriented_Programming_Sem3_2022.pdf'),
            ('Software Engineering', 5, 2024, 'Software_Engineering_Sem5_2024.pdf')
        ]
        
        # Insert all sample records using cursor.executemany
        cursor.executemany(
            'INSERT INTO papers (subject, semester, year, filename) VALUES (?, ?, ?, ?)',
            sample_papers
        )
        
        # Commit (save) the insertions to the database
        connection.commit()
        print(f"Successfully inserted {len(sample_papers)} sample paper records!")
    else:
        print(f"Database already contains {record_count} paper record(s). Skipping sample insertion.")
        
    # Always close the connection after database actions
    connection.close()
    print("Database connection closed. Setup complete!")

if __name__ == '__main__':
    initialize_database()
