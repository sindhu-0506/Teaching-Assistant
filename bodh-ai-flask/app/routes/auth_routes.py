from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from ..database import get_db

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if 'teacher_id' in session:
        return redirect(url_for('main.dashboard'))
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        db = get_db()
        teacher = db.execute(
            'SELECT * FROM teachers WHERE email = ?', (email,)
        ).fetchone()
        if teacher and check_password_hash(teacher['password'], password):
            session['teacher_id'] = teacher['id']
            session['teacher_name'] = teacher['name']
            session['teacher_email'] = teacher['email']
            session['teacher_subject'] = teacher['subject']
            return redirect(url_for('main.dashboard'))
        flash('Invalid email or password.', 'error')
    return render_template('login.html', mode='login')


@auth_bp.route('/signup', methods=['GET', 'POST'])
def signup():
    if 'teacher_id' in session:
        return redirect(url_for('main.dashboard'))
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        subject = request.form.get('subject', '').strip()
        if not name or not email or not password:
            flash('All fields are required.', 'error')
            return render_template('login.html', mode='signup')
        hashed = generate_password_hash(password)
        db = get_db()
        try:
            db.execute(
                'INSERT INTO teachers (name, email, password, subject) VALUES (?, ?, ?, ?)',
                (name, email, hashed, subject)
            )
            db.commit()
            teacher = db.execute('SELECT * FROM teachers WHERE email = ?', (email,)).fetchone()
            session['teacher_id'] = teacher['id']
            session['teacher_name'] = teacher['name']
            session['teacher_email'] = teacher['email']
            session['teacher_subject'] = teacher['subject']
            return redirect(url_for('main.dashboard'))
        except Exception:
            flash('An account with this email already exists.', 'error')
    return render_template('login.html', mode='signup')


@auth_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('main.landing'))
