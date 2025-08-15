from flask import Flask, render_template, request, redirect, url_for
from models import db, Ticket

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tickets.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    tickets = Ticket.query.all()
    return render_template('index.html', tickets=tickets)

@app.route('/add', methods=['GET', 'POST'])
def add_ticket():
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        priority = request.form['priority']
        new_ticket = Ticket(title=title, description=description, priority=priority)
        db.session.add(new_ticket)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add_ticket.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_ticket(id):
    ticket = Ticket.query.get_or_404(id)
    if request.method == 'POST':
        ticket.title = request.form['title']
        ticket.description = request.form['description']
        ticket.priority = request.form['priority']
        ticket.status = request.form['status']
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('edit_ticket.html', ticket=ticket)

@app.route('/delete/<int:id>')
def delete_ticket(id):
    ticket = Ticket.query.get_or_404(id)
    db.session.delete(ticket)
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
