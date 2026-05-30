import sqlite3
from constantes import ARQUIVO_DB

def conectar_banco():
    conn = sqlite3.connect(ARQUIVO_DB)
    conn.row_factory = sqlite3.Row
    return conn, conn.cursor()

def inicializar_banco(): conn, cursor = conectar_banco() cursor.execute("PRAGMA foreign_keys = ON;") cursor.execute(""" CREATE TABLE IF NOT EXISTS ativos ( id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, tipo TEXT NOT NULL, localizacao TEXT NOT NULL, responsavel TEXT NOT NULL );""")
    cursor.execute(""" CREATE TABLE IF NOT EXISTS vulnerabilidades ( id INTEGER PRIMARY KEY AUTOINCREMENT, descricao TEXT NOT NULL, severidade TEXT NOT NULL, status TEXT NOT NULL, responsavel_correcao TEXT, ativo_id INTEGER NOT NULL,
        FOREIGN KEY (ativo_id) REFERENCES ativos (id) ON DELETE CASCADE );""")
    conn.commit()
    conn.close()