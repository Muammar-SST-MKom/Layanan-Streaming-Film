from flask import Flask, render_template, request, jsonify
import mysql.connector
from flask_cors import CORS

app = Flask(__name__,
            static_folder='static',
            template_folder='templates')

CORS(app)  # Aktifkan CORS untuk seluruh aplikasi
# Database connection
import mysql.connector

config = {
  'user': 'root',
  'password': 'root',
  'host': 'localhost',
  'unix_socket': '/Applications/MAMP/tmp/mysql/mysql.sock',
  'database': 'streaming_db',
  'raise_on_warnings': True
}

cnx = mysql.connector.connect(**config)

cursor = cnx.cursor(dictionary=True)

@app.route('/', methods=['Get'])
def index():
    return render_template('index.html')


# List Master Data Kategori Film
@app.route('/kategori', methods=['GET'])
def list_kategori():
    cursor.execute("SELECT * FROM KategoriFilm")
    result = cursor.fetchall()
    return jsonify(result)

# List Data Film dengan Filter & Pencarian
@app.route('/film', methods=['GET'])
def list_film():
    search = request.args.get('search', '')
    kategori = request.args.get('kategori', None)
    query = "SELECT * FROM Film WHERE judul_film LIKE %s"
    params = [f"%{search}%"]
    if kategori:
        query += " AND id_kategori = %s"
        params.append(kategori)
    cursor.execute(query, params)
    result = cursor.fetchall()
    return jsonify(result)

# Informasi Detail Film
@app.route('/film/<int:id_film>', methods=['GET'])
def detail_film(id_film):
    cursor.execute("SELECT * FROM Film WHERE id_film = %s", (id_film,))
    result = cursor.fetchone()
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
