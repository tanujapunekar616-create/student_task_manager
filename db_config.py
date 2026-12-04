import mysql.connector


def get_database_connection():

     connection=mysql.connector.connect(

          host = 'gateway01.ap-southeast-1.prod.aws.tidbcloud.com',
          user = 'udRHpyyzjAwrqzg.root',
          password = 'fAQjFkCfAmkSXc6t',
          database = "student_task_manager1",
          port = 4000
     )

     return connection