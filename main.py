from flask import Flask, request, render_template
import sqlite3
from sqlite3 import Error

app = Flask(__name__)
DATABASE = "fighters.db"

def create_connection(db_file):
    """
    Creates a connection to the database
    :parameter    db_file - the name of the file
    :returns      connection - a connection to the database
    """
    try:
        connection = sqlite3.connect(db_file)
        return connection
    except Error as e:
        print(e)
    return None


@app.route('/')
def render_home():
    return render_template('index.html')


@app.route('/fighters/<era>')
def render_fighters(era):
    title = f"{era.capitalize()} Era Fighters"
    query = "SELECT * FROM fighters WHERE Era= ? ORDER BY Id"
    con = create_connection(DATABASE)
    cur = con.cursor()
    cur.execute(query,(era,))
    fighter_list = cur.fetchall()
    con.close()
    return render_template('fighters.html', fighters=fighter_list, title=title)



if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=True)