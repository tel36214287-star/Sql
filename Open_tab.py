import sqlite3

# 1. Abrir (ou criar) o banco
con = sqlite3.connect("anjos.db")
cursor = con.cursor()

# 2. Criar uma tabela se não existir
cursor.execute("""
CREATE TABLE IF NOT EXISTS anjos (
    id INTEGER PRIMARY KEY,
    number INTEGER,
    nome TEXT
)
""")
con.commit()

# 3. Inserir um registro
cursor.execute("INSERT INTO anjos (number, nome) VALUES (?, ?)", (1, "Vehuiah"))
con.commit()

# 4. Ler dados
cursor.execute("SELECT * FROM anjos")
for linha in cursor.fetchall():
    print(linha)

# 5. Fechar o banco
con.close()
