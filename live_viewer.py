import sqlite3
import time
import os
from datetime import datetime

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def view_database():
    try:
        conn = sqlite3.connect('hospital_management.db')
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        while True:
            clear_screen()
            print("=" * 80)
            print("HOSPITAL DATABASE LIVE VIEWER - {}".format(datetime.now().strftime('%Y-%m-%d %H:%M:%S')))
            print("=" * 80)
            
            try:
                # Patients count
                cursor.execute("SELECT COUNT(*) as count FROM patients")
                patient_count = cursor.fetchone()[0]
                print("\n[PATIENTS]: {}".format(patient_count))
                cursor.execute("SELECT id, name, phone FROM patients LIMIT 3")
                for row in cursor.fetchall():
                    print("   {}. {} - {}".format(row[0], row[1], row[2]))
                
                # Doctors count
                cursor.execute("SELECT COUNT(*) as count FROM doctors")
                doctor_count = cursor.fetchone()[0]
                print("\n[DOCTORS]: {}".format(doctor_count))
                cursor.execute("SELECT id, name, specialization FROM doctors LIMIT 3")
                for row in cursor.fetchall():
                    print("   {}. {} - {}".format(row[0], row[1], row[2]))
                
                # Appointments count
                cursor.execute("SELECT COUNT(*) as count FROM appointments")
                apt_count = cursor.fetchone()[0]
                print("\n[APPOINTMENTS]: {}".format(apt_count))
                cursor.execute("SELECT id, patient_id, doctor_id, status FROM appointments LIMIT 3")
                for row in cursor.fetchall():
                    print("   {}. Patient {} with Doctor {} - {}".format(row[0], row[1], row[2], row[3]))
                
                # Staff count
                cursor.execute("SELECT COUNT(*) as count FROM staff")
                staff_count = cursor.fetchone()[0]
                print("\n[STAFF]: {}".format(staff_count))
                
                # Departments
                cursor.execute("SELECT COUNT(*) as count FROM departments")
                dept_count = cursor.fetchone()[0]
                print("\n[DEPARTMENTS]: {}".format(dept_count))
                
                print("\n" + "=" * 80)
                print("Press Ctrl+C to stop | Refreshing every 2 seconds...")
                print("=" * 80)
                
            except Exception as e:
                print("Error reading database: {}".format(str(e)))
            
            time.sleep(2)  # Refresh every 2 seconds
    
    except Exception as e:
        print("Connection error: {}".format(str(e)))
        print("Make sure hospital_management.db exists in this directory")

if __name__ == '__main__':
    try:
        view_database()
    except KeyboardInterrupt:
        print("\n\nViewer closed.")