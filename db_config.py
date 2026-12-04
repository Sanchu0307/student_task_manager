import mysql.connector

def get_database_connection():

        connection = mysql.connector.connect(

                host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
                user = "4UpQSBGTPfw74uB.root",
                password = "RiC9KvrmbyyoKWDo",
                database = "Student_task_Manager",
                port = 4000
        )

        return connection