import sqlite3

def create_connection():
    return sqlite3.connect("student.db")

def show_all_students():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    print("\nAll Students:")
    for row in rows:
        print(row)
    conn.close()

def get_high_scorers(min_score):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT name, course, score FROM students WHERE score >= ?", (min_score,))
    rows = cursor.fetchall()
    print(f"\nStudents with score >= {min_score}:")
    for row in rows:
        print(row)
    conn.close()

def update_score(name, new_score):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE students SET score = ? WHERE name = ?", (new_score, name))
    conn.commit()
    print(f"\nUpdated {name}'s score to {new_score}")
    conn.close()

# Testing the functions
show_all_students()
get_high_scorers(80)
update_score("Aman", 88)
show_all_students()