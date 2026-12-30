import os
from functools import wraps
from io import BytesIO
import psycopg
from psycopg.rows import dict_row
from flask import Flask, render_template, request, session, redirect, url_for, abort, flash, send_file

app = Flask(__name__)
app.config.update(SECRET_KEY=os.environ.get('APP_SECRET','uniconnect-local-demo-key'), MAX_CONTENT_LENGTH=2*1024*1024, SESSION_COOKIE_HTTPONLY=False, SESSION_COOKIE_SAMESITE='Lax')

def query(sql, args=(), mode='all'):
    with psycopg.connect(host=os.getenv('DB_HOST','127.0.0.1'), port=os.getenv('DB_PORT','5432'), dbname=os.getenv('DB_NAME','uniconnect'), user=os.getenv('DB_USER','uniconnect_lab'), password=os.environ['DB_PASS'], row_factory=dict_row) as conn:
        with conn.cursor() as cur:
            cur.execute(sql,args)
            if mode=='one': return cur.fetchone()
            if mode=='all': return cur.fetchall()

def login_required(fn):
    @wraps(fn)
    def wrapper(*a,**kw):
        if not session.get('uid'): return redirect(url_for('login'))
        return fn(*a,**kw)
    return wrapper

def roles(*allowed):
    def decorate(fn):
        @wraps(fn)
        @login_required
        def wrapper(*a,**kw):
            if session.get('role') not in allowed: abort(403)
            return fn(*a,**kw)
        return wrapper
    return decorate

def log(action):
    query('INSERT INTO activity(actor,action) VALUES (%s,%s)',(session.get('name','Guest'),action),'none')

@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='POST':
        user=query('SELECT * FROM users WHERE username=%s AND password=%s',(request.form['username'],request.form['password']),'one')
        if user:
            session.clear(); session.update(uid=user['id'],name=user['name'],role=user['role']); log('Signed in'); return redirect(url_for('dashboard'))
        flash('Invalid username or password.')
    return render_template('login.html')

@app.post('/logout')
def logout():
    session.clear(); return redirect(url_for('login'))

@app.get('/')
@login_required
def dashboard():
    return render_template('dashboard.html', modules=query('SELECT * FROM modules ORDER BY code'))

@app.route('/profile/<int:uid>',methods=['GET','POST'])
@login_required
def profile(uid):
    user=query('SELECT id,name,email,bio,role FROM users WHERE id=%s',(uid,),'one')
    if not user: abort(404)
    if request.method=='POST':
        if uid!=session['uid']: abort(403)
        query('UPDATE users SET email=%s,bio=%s WHERE id=%s',(request.form['email'],request.form['bio'],uid),'none'); flash('Profile updated.'); return redirect(url_for('profile',uid=uid))
    return render_template('profile.html',user=user)

@app.route('/password',methods=['GET','POST'])
@login_required
def password():
    if request.method=='POST':
        new=request.form['password']
        if not new: flash('Enter a password.')
        else:
            query('UPDATE users SET password=%s WHERE id=%s',(new,session['uid']),'none'); flash('Password changed.')
    return render_template('password.html')

@app.get('/records/<int:uid>')
@login_required
def records(uid):
    user=query("SELECT id,name FROM users WHERE id=%s AND role='student'",(uid,),'one')
    if not user: abort(404)
    grades=query('SELECT m.code,m.title,r.grade FROM results r JOIN modules m ON m.id=r.module_id WHERE r.student_id=%s',(uid,))
    attendance=query('SELECT m.code,a.day,a.status FROM attendance a JOIN modules m ON m.id=a.module_id WHERE a.student_id=%s ORDER BY a.day',(uid,))
    return render_template('records.html',user=user,grades=grades,attendance=attendance)

@app.route('/teaching',methods=['GET','POST'])
@roles('lecturer','admin')
def teaching():
    if request.method=='POST':
        sid=int(request.form['student_id']); mid=int(request.form['module_id'])
        if request.form['kind']=='grade':
            grade=int(request.form['grade'])
            if not 0<=grade<=100: abort(400)
            query('INSERT INTO results VALUES (%s,%s,%s) ON CONFLICT(student_id,module_id) DO UPDATE SET grade=EXCLUDED.grade',(sid,mid,grade),'none')
        else:
            query('INSERT INTO attendance VALUES (%s,%s,%s,%s) ON CONFLICT(student_id,module_id,day) DO UPDATE SET status=EXCLUDED.status',(sid,mid,request.form['day'],request.form['status']),'none')
        flash('Academic record saved.'); return redirect(url_for('teaching'))
    rows=query('SELECT e.student_id,e.module_id,u.name,m.code,r.grade FROM enrollments e JOIN users u ON u.id=e.student_id JOIN modules m ON m.id=e.module_id LEFT JOIN results r ON r.student_id=e.student_id AND r.module_id=e.module_id WHERE m.lecturer_id=%s OR %s=%s ORDER BY m.code,u.name',(session['uid'],session['role'],'admin'))
    return render_template('teaching.html',rows=rows)

@app.route('/tickets',methods=['GET','POST'])
@login_required
def tickets():
    if request.method=='POST':
        if session['role']!='student': abort(403)
        query('INSERT INTO tickets(owner_id,subject,message) VALUES (%s,%s,%s)',(session['uid'],request.form['subject'],request.form['message']),'none'); flash('Ticket submitted.'); return redirect(url_for('tickets'))
    rows=query('SELECT t.*,u.name FROM tickets t JOIN users u ON u.id=t.owner_id WHERE t.owner_id=%s OR %s<>%s ORDER BY t.id DESC',(session['uid'],session['role'],'student'))
    return render_template('tickets.html',rows=rows)

@app.post('/tickets/<int:tid>/reply')
@roles('lecturer','admin')
def reply(tid):
    query('UPDATE tickets SET reply=%s,status=%s WHERE id=%s',(request.form['reply'],request.form['status'],tid),'none'); flash('Reply saved.'); return redirect(url_for('tickets'))

@app.route('/documents',methods=['GET','POST'])
@login_required
def documents():
    if request.method=='POST':
        if session['role']!='student': abort(403)
        f=request.files.get('file')
        if not f or not f.filename: abort(400)
        query('INSERT INTO documents(owner_id,filename,content) VALUES (%s,%s,%s)',(session['uid'],f.filename[:200],f.read()),'none'); flash('Document uploaded.'); return redirect(url_for('documents'))
    rows=query('SELECT d.id,d.filename,u.name FROM documents d JOIN users u ON u.id=d.owner_id WHERE d.owner_id=%s OR %s<>%s ORDER BY d.id',(session['uid'],session['role'],'student'))
    return render_template('documents.html',rows=rows)

@app.get('/documents/<int:did>')
@login_required
def download(did):
    doc=query('SELECT filename,content FROM documents WHERE id=%s',(did,),'one')
    if not doc: abort(404)
    return send_file(BytesIO(bytes(doc['content'])),as_attachment=True,download_name=doc['filename'],mimetype='application/octet-stream')

@app.route('/admin',methods=['GET','POST'])
@roles('admin')
def admin():
    if request.method=='POST':
        role=request.form['role']
        if role not in ('student','lecturer','admin'): abort(400)
        query('UPDATE users SET role=%s WHERE id=%s',(role,int(request.form['uid'])),'none'); flash('Role updated.'); return redirect(url_for('admin'))
    return render_template('admin.html',users=query('SELECT id,username,name,role,email FROM users ORDER BY id'),logs=query('SELECT * FROM activity ORDER BY id DESC LIMIT 50'))

@app.get('/directory')
@login_required
def directory():
    term=request.args.get('q','')
    rows=query('SELECT id,name,role FROM users WHERE name ILIKE %s ORDER BY name',('%'+term+'%',))
    return render_template('directory.html',rows=rows,term=term)

@app.errorhandler(400)
@app.errorhandler(403)
@app.errorhandler(404)
@app.errorhandler(413)
def error(exc):
    return render_template('error.html',message=exc.description,code=exc.code),exc.code

if __name__=='__main__':
    app.run(host='127.0.0.1',port=5000,debug=False)
