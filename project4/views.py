import mysql.connector
from flask import Flask, render_template


app = Flask(__name__, template_folder='htmlfolder')
conn = mysql.connector.connect(
    user='root',
    password='Ravi@2612',
    host='localhost',
    port=3306,
    database='views_db'
)


cursor = conn.cursor()

@app.route('/')
def home():
    cursor.execute('SELECT * FROM views_table')
    datas = cursor.fetchall()
    print(datas)
    return render_template('home.html', datas=datas)

if __name__ == "__main__":
    app.run(debug=True)
