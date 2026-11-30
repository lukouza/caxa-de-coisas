#Importa a biblioteca responsável pelo banco dedados sqlite
import sqlite3

#cria uma conexao com BD e um arquivo escola.db
conexao = sqlite3.connect("escola.db")

#cria um cursor para executar comandos SQL no BD
cursor = conexao.cursor()

#criar tabela de alunos do BD(caso não exista)
cursor.execute("""
CREATE TABLE IF NOT EXISTS alunos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    idade INTEGER NOT NULL,
    curso TEXT NOT NULL)

""")

#Confirmar a criaçao da tabela do BD
conexao.commit()

#Inicia um laço de repetiçao para manter o menu funcionando
while True:
    #exibir as opçoes do menu
    print("\n===== CADASTRO DE ALUNOS =====")
    print("1 - Cadastrar aluno")
    print("2 - Listar alunos")
    print("3 - Excluir alunos")
    print("0 - Sair")

    #Recebe a opção escolhida pelo usuario
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Nome: ")
        idade = int(input("Idade: "))
        curso = input("Curso: ")
    #Insere os dados na tabela alunos
        cursor.execute(
            "INSERT INTO alunos(nome, idade, curso) VALUES (?,?,?)",
            (nome, idade, curso)
        )
        conexao.commit()

        print("Aluno cadastrado com sucesso!")
    elif opcao == "2":
        #Consulta todos o registros existentes na tabela
        cursor.execute("SELECT * FROM alunos")

        #Recupera os registros encontrados
        alunos = cursor.fetchall()

        for aluno in alunos:
            print(f"ID: {aluno[0]} | Nome: {aluno[1]} | Idade: {aluno[2]} | Curso: {aluno[3]}")

    elif opcao == "3":
        id_aluno = int(input("Digite o ID do Aluno: "))
        cursor.execute("DELETE FROM alunos WHERE ID = ?", (id_aluno,))
        conexao.commit()
        print("Aluno excluído com sucesso!")
        #break para o sistema
    elif opcao == "0":
        print("Sistema encerrado!")
        break
    
    else:
        print("Opção Inválida!")
#fecha a conexao com o BD
conexao.close
    
