from flask import Flask
from config import config
from models import  mysql


from auth import auth
from job_routes import jobs
from application_routes import applications


app = Flask(__name__)
app.config.from_object(config)


mysql.init_app(app)


app.register_blueprint(auth)
app.register_blueprint(jobs)
app.register_blueprint(applications)


if __name__  == '__main__':
    app.run(debug = True)