from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash
import yaml
import chatbot_data
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Configure MySQL
db = yaml.safe_load(open('db.yaml'))
app.config['MYSQL_HOST'] = db['mysql_host']
app.config['MYSQL_USER'] = db['mysql_user']
app.config['MYSQL_PASSWORD'] = db['mysql_password']
app.config['MYSQL_DB'] = db['mysql_db']
app.config['SECRET_KEY'] = 'your-secret-key'
app.config['SQLALCHEMY_DATABASE_URI'] = f"mysql://root:@localhost/{db['mysql_db']}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

mysql = mysql.connector.connect(
    host=app.config['MYSQL_HOST'],
    user=app.config['MYSQL_USER'],
    password=app.config['MYSQL_PASSWORD'],
    database=app.config['MYSQL_DB']
)
db = SQLAlchemy(app)

# Add this to your database models
class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    subject = db.Column(db.String(200), nullable=False)
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

@app.route('/')
def home():
    if 'username' in session:
        return redirect(url_for('chat'))
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        userDetails = request.form
        username = userDetails['username']
        email = userDetails['email']
        password = userDetails['password']
        
        cursor = mysql.cursor()
        cursor.execute("INSERT INTO users(username, email, password) VALUES(%s,%s,%s)", 
                   (username, email, generate_password_hash(password)))
        mysql.commit()
        cursor.close()
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        print(f"Login attempt for username: {username}")
        
        try:
            cursor = mysql.cursor()
            cursor.execute("SELECT * FROM users WHERE username = %s", [username])
            user = cursor.fetchone()
            print(f"Found user: {user}")
            cursor.close()
            
            if user and check_password_hash(user[3], password):
                print("Password verified successfully")
                session['username'] = username
                return redirect(url_for('chat'))
            else:
                print("Invalid username or password")
                return render_template('login.html', error="Invalid username or password")
                
        except Exception as e:
            print(f"Database error: {e}")
            return render_template('login.html', error="An error occurred. Please try again.")
            
    return render_template('login.html')

@app.route('/chat')
def chat():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('chat.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

@app.route('/get_response', methods=['POST'])
def get_response():
    user_message = request.json['message']
    response = chatbot_data.get_response(user_message)
    return jsonify({'response': response})

@app.route('/test_db')
def test_db():
    try:
        cursor = mysql.cursor()
        cursor.execute("SELECT 1")
        cursor.close()
        return "Database connection successful!"
    except Exception as e:
        return f"Database error: {e}"

@app.route('/submit-contact', methods=['POST'])
def submit_contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        subject = request.form.get('subject')
        message = request.form.get('message')
        
        new_contact = Contact(
            name=name,
            email=email,
            phone=phone,
            subject=subject,
            message=message
        )
        
        try:
            db.session.add(new_contact)
            db.session.commit()
            flash('Thank you for your message! We will get back to you soon.', 'success')
        except Exception as e:
            print(e)  # For debugging
            db.session.rollback()
            flash('An error occurred. Please try again.', 'error')
            
        return redirect(url_for('chat'))

@app.route('/home')
def home_page():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('chat.html', active_section='home')

@app.route('/about')
def about_page():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('chat.html', active_section='about')

@app.route('/team')
def team_page():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('chat.html', active_section='team')

@app.route('/contact')
def contact_page():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('chat.html', active_section='contact')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Create database tables
    app.run(debug=True) 