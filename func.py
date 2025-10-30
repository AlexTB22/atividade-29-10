import sqlite3
conn = sqlite3.connect("func.db")
cursor = conn.cursor()

def cadastrar_lista():
    
    nome = input("Nome da lista de funcionários: ")
    cursor.execute(f"""
    CREATE TABLE IF NOT EXISTS {nome} (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        {nome}_id INTEGER NOT NULL,
        nomef TEXT NOT NULL,
        salario REAL NOT NULL,
        FOREIGN KEY ({nome}_id) REFERENCES {nome}(id)
    );
    """)
    conn.commit()

def selecionar_tabelas():
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tabelas = cursor.fetchall()
    for tabela in tabelas:
        print(tabelas[0])
    nomest = [t[0] for t in tabelas]
    while True:
        nome=input("escolha uma lista")
        if nome in nomest:
            print(f"Tabela ',{nome},' selecionada!")
            return nome
        else:
            print("não existe a lista")
    
def adicionar_funcionario():
    selecionar_tabelas()
    nomef = input("nome do funcionário: ")
    while True:
        salario = input("Digite o salário: ")
        try:
            numero = float(salario)
            break
        except ValueError:
            print("Por favor, digite um valor válido!")
    cursor.execute(f"""
        INSERT INTO {nome} (nomef, salario)
        VALUES (?, ?);
        """, (nomef, salario))
    conn.commit()

def listar_funcionario():
    selecionar_tabelas()
    cursor.execute(f"SELECT nomef FROM {nome}")
    for namae in cursor.fetchall():
        print(namae)

def procurar_funcionario():
    selecionar_tabelas()
    nome_procurado = input("Digite o nome do funcionário: ")
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tabelas = [t[0] for t in cursor.fetchall()]
    achados = []

    for tabela in tabelas:
        try:
            cursor.execute(f"SELECT * FROM {tabela} WHERE nome = ?", (nome_procurado,))
            resultados = cursor.fetchall()
            for r in resultados:
                achados.append((tabela, r)) 
        except sqlite3.OperationalError:
            pass

    if achados:
        for tabela, linha in achados:
            print(f"Tabela: {tabela}, Dados: {linha}")
    else:
        print("Funcionário não encontrado em nenhuma tabela.")  

def media_salario():
    print("escolha uma lista para calcular a média salarial de seus funcionarios")
    selecionar_tabelas()
    nome=nome
    cursor.execute(f"SELECT AVG salario FROM {nome}")
    quant = cursor.fetchone()[0]


    
def menu():
    while True:
        print("Digite o respectivo número da opção para executa-la 1. Criar nova lista - 2. Adicionar funcionário - 3. Listar funcionários - 4. Procurar funcionário - 5. Calcular média salarial 0. Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_lista()
        elif opcao == "2":
            adicionar_funcionario()
        elif opcao == "3":
            listar_funcionario()
        elif opcao == "4":
            procurar_funcionario()
        elif opcao == "5":
            media_salario()
        elif opcao == "0":
            print("Encerrando ...")
            conn.close()
            break
        else:
            print("Opção inválida, tente novamente.")

if __name__ == "__main__":
    menu()