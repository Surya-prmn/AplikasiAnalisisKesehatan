from .database import get_connection

class HealthModel:
    def add_record(self, berat, tinggi, tekanan, catatan):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO health (berat, tinggi, tekanan, catatan) VALUES (?, ?, ?, ?)",
            (berat, tinggi, tekanan, catatan)
        )
        conn.commit()
        conn.close()

    def get_all_records(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, berat, tinggi, tekanan, catatan FROM health")
        rows = cursor.fetchall()
        conn.close()
        return rows

    def delete_record(self, record_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM health WHERE id = ?", (record_id,))
        conn.commit()
        conn.close()
