import os
import psycopg2

conn = psycopg2.connect(
    dbname="cse412_phase3",
    user="postgres",
    password=os.getenv("PGPASSWORD")
)
cur = conn.cursor()

cur.execute("""INSERT INTO app_user (name, email, password_hash, role) VALUES
('Suhaib Siddiqui', 'suhaib@asu.edu', 'pw1', 'STUDENT'),
('Chelsea Gomez', 'chelsea@asu.edu', 'pw2', 'STUDENT'),
('Johnnessa Barroquillo', 'johnnessa@asu.edu', 'pw3', 'STUDENT')""")

cur.execute("""INSERT INTO building (building_name, building_code, address) VALUES
('Brickyard Engineering', 'BYENG', '699 S Mill Ave'),
('Noble Science Library', 'NOBLE', '601 E Tyler Mall')""")

cur.execute("""INSERT INTO room (building_id, room_number, capacity, room_type) VALUES
(1, '101', 6, 'Study Room'),
(1, '102', 8, 'Study Room'),
(2, '201', 10, 'Group Study Room'),
(2, '202', 4, 'Quiet Study Room')""")

cur.execute("""INSERT INTO availability
(room_id, date, start_time, end_time, status) VALUES
(1, '2026-12-01', '10:00', '11:00', 'AVAILABLE'),
(1, '2026-12-01', '11:00', '12:00', 'AVAILABLE'),
(2, '2026-12-01', '10:00', '11:00', 'AVAILABLE'),
(3, '2026-12-01', '13:00', '14:00', 'AVAILABLE'),
(4, '2026-12-01', '14:00', '15:00', 'AVAILABLE')""")

conn.commit()
cur.close()
conn.close()

print("sample data added")
