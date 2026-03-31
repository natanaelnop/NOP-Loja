import cadastro
import mysql.connector as mysql
import menu, random
import os
from dotenv import load_dotenv

load_dotenv()
senha = os.getenv("DB_PASSWORD")

def cadastrar_produto():
    try:
        conexao = mysql.connect(host="localhost", user="root", password=senha, database="loja")
        cursor = conexao.cursor(buffered=True)
    except mysql.Error as erro:
            print(f"Erro no MySQL: {erro}. Configure a senha no arquivo (.env)")

    print("\nDigite:")
    print("1 - Para cadastrar pelo nome")
    print("2 - Para cadastrar pelo codigo do produto")
    escolha = input("Deseja cadastrar de qual forma? ")

    if escolha == '1':
        nome_escolhido = input("Nome do produto:").strip().lower()
        verificar = 'SELECT nome_produto FROM loja WHERE nome_produto = %s'
        cursor.execute(verificar, (nome_escolhido,))
        resultados = cursor.fetchone()
        if resultados:
            print("Produto ja existe no sistema")
        else:
            valor = input("Digite o valor do produto a ser cadastrado")
            estoque = input("Quantas unidades deseja adicionar: ")
            codigo = random.randint(100000, 999999)

            dados = (nome_escolhido, valor, estoque, codigo)

            comando = 'INSERT INTO loja (nome_produto, valor_produto, estoque, codigo) VALUES (%s, %s, %s, %s)'
            cursor.execute(comando,dados)
            conexao.commit()
            print("Produto cadastrado com sucesso")

    elif escolha == '2':
        codigo_escolhido = input("Digite o codigo escolhido (6 digitos):")
        verificar = 'SELECT codigo FROM loja WHERE codigo = %s'
        cursor.execute(verificar, (codigo_escolhido,))
        resultados = cursor.fetchone()
        if resultados:
            print("Algum produto no sistema ja utiliza esse coodigo")
        else:
            nome = input("Digite o nome do produto: ")
            valor = input("Digite o valor do produto: ")
            estoque = input("Digite a quantidade que iniciará o estoque: ")

            dados = (nome, valor, estoque, codigo_escolhido)
            comando = 'INSERT INTO loja (nome_produto, valor_produto, estoque, codigo) VALUES (%s, %s, %s, %s)'
            cursor.execute(comando, dados)
            conexao.commit()
            print("Produto cadastrado com sucesso")
    else:
        print("Opcao invalida")

    cursor.close()
    conexao.close()