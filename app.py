from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)
DB_PATH = os.path.join(os.path.dirname(__file__), 'visitas.db')

def conectar():
    return sqlite3.connect(DB_PATH)

@app.route('/')
def home():
    conn = conectar()
    c = conn.cursor()
    c.execute('SELECT * FROM internos')
    internos = c.fetchall()
    c.execute('SELECT * FROM visitantes')
    visitantes = c.fetchall()
    conn.close()
    return render_template('index.html', internos=internos, visitantes=visitantes, title='Sistema de Agendamento PIB')

@app.route('/cadastrar_interno', methods=['POST'])
def cadastrar_interno():
    nome = request.form['nome']
    identificacao = request.form['identificacao']
    conn = conectar()
    c = conn.cursor()
    try:
        c.execute('INSERT INTO internos (nome, identificacao) VALUES (?, ?)', (nome, identificacao))
        conn.commit()
    except Exception as e:
        print('Erro ao cadastrar interno:', e)
    finally:
        conn.close()
    return redirect(url_for('home'))

@app.route('/cadastrar_visitante', methods=['POST'])
def cadastrar_visitante():
    nome = request.form['nome']
    identificacao = request.form['identificacao']
    conn = conectar()
    c = conn.cursor()
    try:
        c.execute('INSERT INTO visitantes (nome, identificacao) VALUES (?, ?)', (nome, identificacao))
        conn.commit()
    except Exception as e:
        print('Erro ao cadastrar visitante:', e)
    finally:
        conn.close()
    return redirect(url_for('home'))

@app.route('/agendar', methods=['GET', 'POST'])
def agendar():
    conn = conectar()
    c = conn.cursor()
    if request.method == 'POST':
        interno_id = request.form['interno_id']
        visitante_id = request.form['visitante_id']
        data_visita = request.form['data_visita']
        tipo_visita = request.form['tipo_visita']
        c.execute(
            'INSERT INTO agendamentos (interno_id, visitante_id, data_visita, tipo_visita) VALUES (?, ?, ?, ?)',
            (interno_id, visitante_id, data_visita, tipo_visita)
        )
        conn.commit()
        conn.close()
        return redirect(url_for('home'))
    else:
        c.execute('SELECT * FROM internos')
        internos = c.fetchall()
        c.execute('SELECT * FROM visitantes')
        visitantes = c.fetchall()
        conn.close()
        return render_template('agendar.html', internos=internos, visitantes=visitantes, title='Agendar Visita')

@app.route('/agendamentos')
def listar_agendamentos():
    conn = conectar()
    c = conn.cursor()
    c.execute('''SELECT a.id, i.nome, v.nome, a.data_visita, a.tipo_visita, a.status
                 FROM agendamentos a
                 JOIN internos i ON a.interno_id = i.id
                 JOIN visitantes v ON a.visitante_id = v.id
                 ORDER BY a.data_visita DESC''')
    agendamentos = c.fetchall()
    conn.close()
    return render_template('agendamentos.html', agendamentos=agendamentos, title='Agendamentos')

if __name__ == '__main__':
    # Only for local development: the hosting provider will use a WSGI server.
    app.run(host='0.0.0.0', port=5000, debug=True)
