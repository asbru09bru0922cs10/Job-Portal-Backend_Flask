from flask import Blueprint, request, jsonify, session
from models import mysql


jobs = Blueprint('jobs', __name__)

# CREATE JOB (Recruiters only)

@jobs.route('/jobs', methods = ["POST"])
def create_job():
    if session.get('role') != 'recruiter':
        return jsonify({"message" : "Unauthorized"}), 403

    data = request.get_json()

    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO jobs (title, description, company, recruiter_id) VALUES (%s, %s, %s, %s)", (data['title'], data['description'], data['company'], data['user_id']))
    mysql.connection.commit()
    cur.close()


    return jsonify({"message" : "Job Created"})


# GET ALL JOBS

@jobs.route("/jobs", methods = ["GET"])
def get_jobs():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM jobs")
    rows = cur.fetchall()
    cur.close()

    result = []
    for r in rows:
        result.append({
            "id" : r[0],
            "title" : r[1],
            "description" : r[2],
            "company" : r[3]
        })


    return jsonify(result)

# DELETE JOB

@jobs.route("/jobs/<int:id>", methods = ["DELETE"])
def delete_job(id):
    if session.get('roe') != 'recruiter':
        return jsonify({"message" : "Unauthorized"}), 403


    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM jobs WHERE id = %s", (id, ))
    mysql.connection.commit()
    cur.close()


    return jsonify({"message" : "Job Deleted"})