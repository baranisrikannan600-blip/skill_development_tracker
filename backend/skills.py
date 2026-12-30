from backend.database import connect_database


# Add new skill
def add_skill(skill_name, category, target_hours):

    conn = connect_database()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO skills
        (skill_name, category, target_hours, completed_hours)
        VALUES (?, ?, ?, 0)
    """, (skill_name, category, target_hours))

    conn.commit()
    conn.close()


# Display all skills
def get_skills():

    conn = connect_database()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM skills")

    records = cursor.fetchall()

    conn.close()

    return records


# Update learning progress
def update_progress(skill_id, completed_hours):

    conn = connect_database()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE skills
        SET completed_hours = ?
        WHERE id = ?
    """, (completed_hours, skill_id))

    conn.commit()
    conn.close()


# Delete a skill
def delete_skill(skill_id):

    conn = connect_database()

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM skills WHERE id = ?",
        (skill_id,)
    )

    conn.commit()

    conn.close()
