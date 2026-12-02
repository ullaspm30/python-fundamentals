import sqlite3

# Create a database connection
conn = sqlite3.connect("student.db")
cursor = conn.cursor()

# Create a table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    course TEXT,
    score INTEGER
)
""")

# Insert some data
cursor.execute("INSERT INTO students (name, course, score) VALUES (?, ?, ?)", 
               ("Rahul", "AI Systems", 85))
cursor.execute("INSERT INTO students (name, course, score) VALUES (?, ?, ?)", 
               ("Priya", "Data Engineering", 92))
cursor.execute("INSERT INTO students (name, course, score) VALUES (?, ?, ?)", 
               ("Aman", "Machine Learning", 78))

conn.commit()

# Read the data
print("All Students:")
cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Close connection
conn.close()