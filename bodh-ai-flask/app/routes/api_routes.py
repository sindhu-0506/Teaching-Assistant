from flask import Blueprint, request, jsonify, session
from ..database import get_db
from ..services import ai_service

api_bp = Blueprint('api', __name__, url_prefix='/api')


def teacher_required():
    if 'teacher_id' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    return None


# ── Students ──────────────────────────────────────────────
@api_bp.route('/students', methods=['POST'])
def add_student():
    err = teacher_required()
    if err:
        return err
    data = request.get_json()
    name = data.get('name', '').strip()
    class_name = data.get('className', '').strip()
    if not name or not class_name:
        return jsonify({'error': 'Name and class are required'}), 400
    db = get_db()
    cur = db.execute(
        'INSERT INTO students (teacher_id, name, class) VALUES (?, ?, ?)',
        (session['teacher_id'], name, class_name)
    )
    db.commit()
    return jsonify({'id': cur.lastrowid, 'name': name, 'class': class_name})


@api_bp.route('/students/<int:student_id>', methods=['DELETE'])
def delete_student(student_id):
    err = teacher_required()
    if err:
        return err
    db = get_db()
    # Verify ownership
    student = db.execute(
        'SELECT * FROM students WHERE id = ? AND teacher_id = ?',
        (student_id, session['teacher_id'])
    ).fetchone()
    if not student:
        return jsonify({'error': 'Not found'}), 404
    db.execute('DELETE FROM students WHERE id = ?', (student_id,))
    db.commit()
    return jsonify({'success': True})


# ── Tests ─────────────────────────────────────────────────
@api_bp.route('/tests', methods=['POST'])
def add_test():
    err = teacher_required()
    if err:
        return err
    data = request.get_json()
    test_name = data.get('test_name', '').strip()
    content = data.get('content', '')
    max_marks = int(data.get('max_marks', 100))
    if not test_name:
        return jsonify({'error': 'Test name is required'}), 400
    db = get_db()
    cur = db.execute(
        'INSERT INTO tests (teacher_id, test_name, content, max_marks) VALUES (?, ?, ?, ?)',
        (session['teacher_id'], test_name, content, max_marks)
    )
    db.commit()
    return jsonify({'id': cur.lastrowid, 'test_name': test_name, 'max_marks': max_marks})


# ── Scores ────────────────────────────────────────────────
@api_bp.route('/scores/test/<int:test_id>')
def get_test_scores(test_id):
    err = teacher_required()
    if err:
        return err
    db = get_db()
    rows = db.execute(
        '''SELECT s.name as student_name, sc.marks, sc.ai_remark, t.max_marks
           FROM scores sc
           JOIN students s ON sc.student_id = s.id
           JOIN tests t ON sc.test_id = t.id
           WHERE sc.test_id = ?''',
        (test_id,)
    ).fetchall()
    return jsonify([dict(r) for r in rows])


@api_bp.route('/scores', methods=['POST'])
def add_score():
    err = teacher_required()
    if err:
        return err
    data = request.get_json()
    student_id = int(data.get('student_id'))
    test_id = int(data.get('test_id'))
    marks = int(data.get('marks'))
    ai_remark = data.get('ai_remark', '')
    db = get_db()
    cur = db.execute(
        'INSERT INTO scores (student_id, test_id, marks, ai_remark) VALUES (?, ?, ?, ?)',
        (student_id, test_id, marks, ai_remark)
    )
    db.commit()
    return jsonify({'id': cur.lastrowid, 'success': True})


# ── AI Endpoints ──────────────────────────────────────────
@api_bp.route('/ai/generate', methods=['POST'])
def ai_generate():
    err = teacher_required()
    if err:
        return err
    data = request.get_json()
    prompt_type = data.get('type', 'chat')
    input_text = data.get('input', '').strip()
    if not input_text:
        return jsonify({'error': 'Input is required'}), 400
    try:
        if prompt_type == 'lesson':
            result = ai_service.generate_lesson_plan(input_text)
        elif prompt_type == 'questions':
            result = ai_service.generate_questions(input_text)
        else:
            result = ai_service.generate_content(input_text)
        return jsonify({'result': result})
    except ValueError as e:
        return jsonify({'error': str(e)}), 503
    except Exception as e:
        return jsonify({'error': f'AI error: {str(e)}'}), 500


@api_bp.route('/ai/remark', methods=['POST'])
def ai_remark():
    err = teacher_required()
    if err:
        return err
    data = request.get_json()
    marks = int(data.get('marks', 0))
    max_marks = int(data.get('max_marks', 100))
    test_name = data.get('test_name', 'the test')
    try:
        remark = ai_service.generate_remark(marks, max_marks, test_name)
        return jsonify({'remark': remark})
    except ValueError as e:
        return jsonify({'error': str(e)}), 503
    except Exception as e:
        return jsonify({'error': f'AI error: {str(e)}'}), 500


@api_bp.route('/analytics')
def analytics_data():
    err = teacher_required()
    if err:
        return err
    db = get_db()
    tid = session['teacher_id']
    test_perf = db.execute(
        '''SELECT t.test_name,
                  ROUND(AVG(CAST(sc.marks AS FLOAT) / t.max_marks * 100), 1) as avg_percent
           FROM tests t
           LEFT JOIN scores sc ON t.id = sc.test_id
           WHERE t.teacher_id = ?
           GROUP BY t.id
           ORDER BY t.id''', (tid,)
    ).fetchall()
    return jsonify([dict(r) for r in test_perf])
