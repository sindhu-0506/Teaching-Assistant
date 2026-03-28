from flask import Blueprint, render_template, redirect, url_for, session
from functools import wraps
from ..database import get_db

main_bp = Blueprint('main', __name__)


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'teacher_id' not in session:
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated


@main_bp.route('/')
def landing():
    if 'teacher_id' in session:
        return redirect(url_for('main.dashboard'))
    return render_template('index.html')


@main_bp.route('/dashboard')
@login_required
def dashboard():
    db = get_db()
    tid = session['teacher_id']
    total_students = db.execute(
        'SELECT COUNT(*) as c FROM students WHERE teacher_id = ?', (tid,)
    ).fetchone()['c']
    total_tests = db.execute(
        'SELECT COUNT(*) as c FROM tests WHERE teacher_id = ?', (tid,)
    ).fetchone()['c']
    avg_row = db.execute(
        '''SELECT AVG(CAST(sc.marks AS FLOAT) / t.max_marks * 100) as avg
           FROM scores sc
           JOIN tests t ON sc.test_id = t.id
           WHERE t.teacher_id = ?''', (tid,)
    ).fetchone()
    avg_score = round(avg_row['avg'] or 0)
    return render_template('dashboard.html',
                           total_students=total_students,
                           total_tests=total_tests,
                           avg_score=avg_score,
                           active='dashboard')


@main_bp.route('/students')
@login_required
def students():
    db = get_db()
    tid = session['teacher_id']
    student_list = db.execute(
        'SELECT * FROM students WHERE teacher_id = ? ORDER BY name', (tid,)
    ).fetchall()
    return render_template('students.html',
                           students=student_list,
                           active='students')


@main_bp.route('/tests')
@login_required
def tests():
    db = get_db()
    tid = session['teacher_id']
    test_list = db.execute(
        'SELECT * FROM tests WHERE teacher_id = ? ORDER BY id DESC', (tid,)
    ).fetchall()
    student_list = db.execute(
        'SELECT * FROM students WHERE teacher_id = ? ORDER BY name', (tid,)
    ).fetchall()
    return render_template('tests.html',
                           tests=test_list,
                           students=student_list,
                           active='tests')


@main_bp.route('/ai-tools')
@login_required
def ai_tools():
    return render_template('ai_tools.html', active='ai-tools')


@main_bp.route('/analytics')
@login_required
def analytics():
    db = get_db()
    tid = session['teacher_id']
    total_students = db.execute(
        'SELECT COUNT(*) as c FROM students WHERE teacher_id = ?', (tid,)
    ).fetchone()['c']
    total_tests = db.execute(
        'SELECT COUNT(*) as c FROM tests WHERE teacher_id = ?', (tid,)
    ).fetchone()['c']
    avg_row = db.execute(
        '''SELECT AVG(CAST(sc.marks AS FLOAT) / t.max_marks * 100) as avg
           FROM scores sc
           JOIN tests t ON sc.test_id = t.id
           WHERE t.teacher_id = ?''', (tid,)
    ).fetchone()
    avg_score = round(avg_row['avg'] or 0)
    test_perf = db.execute(
        '''SELECT t.test_name,
                  ROUND(AVG(CAST(sc.marks AS FLOAT) / t.max_marks * 100), 1) as avg_percent
           FROM tests t
           LEFT JOIN scores sc ON t.id = sc.test_id
           WHERE t.teacher_id = ?
           GROUP BY t.id
           ORDER BY t.id''', (tid,)
    ).fetchall()
    return render_template('analytics.html',
                           total_students=total_students,
                           total_tests=total_tests,
                           avg_score=avg_score,
                           test_perf=list(test_perf),
                           active='analytics')


@main_bp.route('/profile')
@login_required
def profile():
    return render_template('profile.html', active='profile')
