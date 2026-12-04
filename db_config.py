import mysql.connector

def get_database_connection():

    connection = mysql.connector.connect(
        host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user="EPZC1YAchsh4DzW.root",
        password="C4xcf9xPf9CbHunt",
        database="student_task_manager_new",
        port=4000
    )

    return connection