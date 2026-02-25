from extensions import db

class Note(db.Model):
    __tablename__ = 'notes'
    note_id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(40), nullable=False)
    content = db.Column(db.String(120), nullable=False)

    def __init__(self, title, content):
        self.title = title
        self.content = content

    def __repr__(self):
        return f'<Note {self.note_id}>'
    
    def to_dict(self):
        return {
            'note_id': self.note_id,
            'title': self.title,
            'content': self.content
        }