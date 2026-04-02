import sqlite3
import os

db_path = 'vendas.db'

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS vendas (
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        NOME_CLIENTE TEXT NOT NULL,
        SEXO TEXT NOT NULL,
        ID_PRODUTO INTEGER NOT NULL,
        NOME_PRODUTO TEXT NOT NULL,
        QTD INTEGER NOT NULL
    )
''')
print("✓ Tabela criada com sucesso!")

dados = [
    (1, 'Florismar', 'Masculino', 1, 'Água', 20),
    (2, 'Jusemar', 'Masculino', 2, 'Coca', 10),
    (3, 'Magaiver', 'Masculino', 3, 'Água', 44),
    (4, 'Jurema', 'Feminino', 4, 'Fanta', 2),
    (5, 'Maria Flor', 'Feminino', 5, 'Suco', 33)
]

for registro in dados:
    cursor.execute('''
        INSERT OR IGNORE INTO vendas (ID, NOME_CLIENTE, SEXO, ID_PRODUTO, NOME_PRODUTO, QTD)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', registro)

conn.commit()
print(f"✓ {len(dados)} registros inseridos com sucesso!")

print("\n" + "="*50)
print("CONSULTA 1: Clientes do sexo feminino")
print("="*50)
cursor.execute("SELECT * FROM vendas WHERE SEXO = 'Feminino'")
for row in cursor.fetchall():
    print(f"ID: {row[0]} | Cliente: {row[1]} | Produto: {row[4]} | QTD: {row[5]}")

print("\n" + "="*50)
print("CONSULTA 2: Clientes masculinos que compraram Água")
print("="*50)
cursor.execute("SELECT * FROM vendas WHERE SEXO = 'Masculino' AND NOME_PRODUTO = 'Água'")
for row in cursor.fetchall():
    print(f"ID: {row[0]} | Cliente: {row[1]} | Produto: {row[4]} | QTD: {row[5]}")

conn.close()
print("\n✓ Conexão fechada com sucesso!")