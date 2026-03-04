import mysql.connector
import random
import csv
from datetime import datetime

#DATABASE CONNECTION
def connect_to_db():
    try:
        conn = mysql.connector.connect(
            host="localhost",       
            user="root",          
            password="",          
            database="db_timetable"
        )
        print("✅ Connected to Database")
        return conn
    except mysql.connector.Error as err:
        print(f"❌ Database connection failed: {err}")
        return None


#FETCH DATA
def fetch_data(cursor):
    cursor.execute("SELECT * FROM sections")
    sections = cursor.fetchall()

    cursor.execute("SELECT * FROM subjects")
    subjects = cursor.fetchall()

    cursor.execute("SELECT * FROM teachers")
    teachers = cursor.fetchall()

    cursor.execute("SELECT * FROM classrooms")
    classrooms = cursor.fetchall()

    return sections, subjects, teachers, classrooms


#TIMETABLE GENERATION
def generate_timetable(sections, subjects, teachers, classrooms):
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    time_slots = ["9:00-10:00", "10:00-11:00", "11:00-12:00", "1:50-2:50", "2:50-3:50"]
    # Split rooms
    lab_rooms = [room for room in classrooms if room[3].lower() == 'lab']
    class_rooms = [room for room in classrooms if room[3].lower() == 'classroom']

    timetable_entries = []

    for section in sections:
        section_id = section[0]
        random.shuffle(subjects)
        assigned_teachers = {t[2]: t[0] for t in teachers}

        for day in days:
            used_slots = set()
            for slot in time_slots:
                subject = random.choice(subjects)
                subject_id = subject[0]
                subject_type = subject[3]

                teacher_id = assigned_teachers.get(subject_id, None)

                #room type
                room = random.choice(lab_rooms if subject_type.lower() == 'lab' else class_rooms)
                classroom_id = room[0]

                if slot not in used_slots:
                    used_slots.add(slot)
                    timetable_entries.append((section_id, subject_id, teacher_id, day, slot, classroom_id))

    return timetable_entries


#INSERT INTO DATABASE
def insert_timetable(cursor, conn, timetable_entries):
    cursor.execute("DELETE FROM timetable")
    query = """
        INSERT INTO timetable (section_id, subject_id, teacher_id, day, time_slot, classroom_id)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    cursor.executemany(query, timetable_entries)
    conn.commit()
    print(f"🗓 Total entries inserted: {cursor.rowcount}")


#EXPORT TO CSV
def export_to_csv(cursor):
    cursor.execute("""
        SELECT s.section_name, sub.subject_name, t.teacher_name, tt.day, tt.time_slot, c.room_name, c.room_type
        FROM timetable tt
        JOIN sections s ON tt.section_id = s.section_id
        JOIN subjects sub ON tt.subject_id = sub.subject_id
        JOIN teachers t ON tt.teacher_id = t.teacher_id
        JOIN classrooms c ON tt.classroom_id = c.room_id
        ORDER BY s.section_name, 
                 FIELD(tt.day, 'Monday','Tuesday','Wednesday','Thursday','Friday'),
                 tt.time_slot
    """)
    rows = cursor.fetchall()

    filename = f"timetable_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["Section", "Subject", "Teacher", "Day", "Time Slot", "Room", "Room Type"])

        current_section = None
        for row in rows:
            if current_section != row[0]:

                if current_section is not None:
                    writer.writerow([])
                writer.writerow([f"--- {row[0]} ---"])
                current_section = row[0]
            writer.writerow(row)

    print(f"📁 Timetable exported successfully → {filename}")


#MAIN
def main():
    conn = connect_to_db()
    if not conn:
        return

    cursor = conn.cursor()

    sections, subjects, teachers, classrooms = fetch_data(cursor)
    if not sections:
        print("⚠️ No sections found in database!")
        return

    timetable_entries = generate_timetable(sections, subjects, teachers, classrooms)
    insert_timetable(cursor, conn, timetable_entries)
    print(f"✅ Timetable generated successfully for {len(sections)} sections!")

    export_to_csv(cursor)

    cursor.close()
    conn.close()
    print("🔒 Connection closed.")


if __name__ == "__main__":
    main()
