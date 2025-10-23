import sqlite3
conn = sqlite3.connect("visitas.db")
c = conn.cursor()
c.execute("""CREATE TABLE IF NOT EXISTS internos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    identificacao TEXT UNIQUE NOT NULL
)""")
c.execute("""CREATE TABLE IF NOT EXISTS visitantes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    identificacao TEXT UNIQUE NOT NULL
)""")
c.execute("""CREATE TABLE IF NOT EXISTS agendamentos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    interno_id INTEGER NOT NULL,
    visitante_id INTEGER NOT NULL,
    data_visita DATE NOT NULL,
    tipo_visita TEXT NOT NULL,
    status TEXT DEFAULT 'pendente',
    FOREIGN KEY (interno_id) REFERENCES internos(id),
    FOREIGN KEY (visitante_id) REFERENCES visitantes(id)
)""")
conn.commit()
conn.close()
print("Banco de dados criado com sucesso: visitas.db")
