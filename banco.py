import sqlite3
banco = 'biblioteca.db'

def conectar():
    conn = sqlite3.connect(banco)
    return conn 

def executar(query):
    conn = conectar() # abre a conexão com o banco de dados
    cursor = conn.cursor() # envia os comandos sql para o banco de dados
    cursor.execute(query) # executa a query 
    conn.commit() # o commit grava as alterações 
    conn.close() # fecha o banco de dados 

def consultar(query):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(query)
    resultado = cursor.fetchall()
    conn.close()
    return resultado    