import sqlite3

def conectar():
    conn = sqlite3.connect("C:\\Users\\MarcoOliveira\\OneDrive - RAIAR ORGANICOS S.A\Python\\Plataforma de Exercícios\\data\\usuario.db")
    return conn


def criar_tabela():

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios(
        usuario TEXT PRIMARY KEY,
        pontos INTEGER,
        fase INTEGER
    )
    """)

    conn.commit()
    conn.close()


def criar_usuario(usuario):

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT OR IGNORE INTO usuarios VALUES(?,?,?)
    """,(usuario,0,1))

    conn.commit()
    conn.close()


def atualizar(usuario,pontos,fase):

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE usuarios
    SET pontos=?, fase=?
    WHERE usuario=?
    """,(pontos,fase,usuario))

    conn.commit()
    conn.close()


def carregar(usuario):

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT pontos,fase FROM usuarios WHERE usuario=?",(usuario,))
    dados = cursor.fetchone()

    conn.close()

    return dados