from flask import Blueprint, request, jsonify, session
from models import mysql

applications = Blueprint('applications', __name__)


# APPLY JOB

@applications.route("/apply/<int:job_id>", methods =["POST"])
def apply_job(job_id):
    if session.get('role') != 'seeker':
        return jsonify({"message" : "Only Job Seekers Can Apply"}), 403

    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO applications (user_id, job_id) VALUES (%s, %s)", (session['user_id'], job_id))
    mysql.connection.commit()
    cur.close()

    return jsonify({"message" : "Applied Successfully"})


# VIEW APPLICATIONS (Recruiter)

@applications.route("/applications", methods = ["GET"])
def view_applications():
    if session.get('role') != 'recruiter':
        return jsonify({"message" : "Unauthorized"}), 403

    cur = mysql.connection.cursor()
    cur.execute("""SELECT users, name, jobs, title FROM applications JOIN users ON applications. user_id = users_id 
                    JOIN jobs ON applications. job_id = jobs_id""")
    rows = cur.fetchall()
    cur.close()

    result = []
    for r in rows:
        result.append({
            "applicant" : r[0],
            "job" : r[1]
        })


    return jsonify(result)