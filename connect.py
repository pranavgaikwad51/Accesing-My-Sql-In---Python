# ------- First Step is to install All neccesarry Libraries 🧑🏻‍🏫-------
import pymysql
import pandas as pd

# ------- Connecting With Sql server 🌐-----------

conn = pymysql.connect(

    host = 'localhost',     # we locally run all the system
    user = 'root',
    password = '********',
    database = 'b4_kammgar'
)

#   loadingg database table in pandas

df = pd.read_sql("select * from majdoor",conn)

print(df)
