from flask import Flask, jsonify,render_template, request
import os 
from dotenv import load_dotenv


from config.database import getDatabase
from routes.book import book_bp
from routes.auth import auth_bp
from routes.admin import admin_bp

app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False

load_dotenv()
app.secret_key = os.getenv("SECRET_KEY")

app.register_blueprint(book_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(admin_bp)



@app.route("/")
def index():
    return render_template("index.html")

#örnek args kullanımı
@app.route("/bookInfoArgs",methods=["GET"])
def bookInfoArgs():
    book_id = request.args.get("book_id")
    c = getDatabase()
    cur = c.cursor(dictionary=True)
    
    cur.execute("SELECT * FROM book WHERE book_id =%s",(book_id,))
    kitap = cur.fetchone()
    
    return f"bulunan kitap: {kitap}"


    
    
    
    

if __name__ == '__main__':
    app.run(debug=True, port=5000)
    
    
    
    