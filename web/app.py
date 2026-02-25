from flask import Flask, render_template, request, redirect, url_for, flash, session
from extensions import db, init_db
from models import Note
from os import urandom
from datetime import datetime
import uuid

app = Flask(__name__)
app.secret_key = urandom(24)

init_db(app)

def set_message(msg: str, type: str):
    id = str(uuid.uuid4())
    session['message'] = {
        'id': id,
        'text': msg,
        'type': type
    }

@app.before_request
def init_request():
    if 'message' not in session:
        session.modified = True

@app.context_processor
def utility_processor():
    def new_message(msg: str, type: str='info'):
        set_message(msg, type)
    
    def get_message():
        return session.get('message')
    
    def get_notes():
        return [note.to_dict() for note in Note.query.all()]
    
    return {
        'current_year': datetime.now().year,
        'set_message': new_message,
        'get_message': get_message,
        'get_notes': get_notes
    }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/add', methods=['GET', 'POST'])
def add_note():
    if request.method == 'GET':
        return render_template('add-note.html')
    elif request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')

        if not title or not content:
            set_message('Заголовок и содержимое заметки объязательны к заполнению!', 'danger')
            return redirect(url_for('add_note'))
        
        new_note = Note(title, content)

        db.session.add(new_note)
        db.session.commit()

        set_message(f'Заметка с заголовком {title} успешно создана!', 'success')
        return redirect(url_for('notes_list'), 302, { 'message': 'Заметка успешно создана' })

@app.route('/count')
def notes_count():
    count = len(Note.query.all())
    set_message(f'Всего заметок: {count}', 'info')
    return redirect(url_for('index'))

@app.route('/list')
def notes_list():
    return render_template('notes-list.html')

@app.route('/notes')
def get_notes():
    return render_template('notes-list.html')

@app.route('/remove-note/<int:note_id>')
def remove_note(note_id):
    Note.query.filter_by(note_id=note_id).delete()
    db.session.commit()
    set_message('Заметка успешно удалена', 'success')
    return redirect(url_for('notes_list'), 302, {'message': 'заметка удалена'})

@app.route('/remove-message', methods=['POST'])
def remove_message():
    session['message'] = None
    return { 'message': 'Уведомление удалено' }, 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)
