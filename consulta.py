import menu
import mysql.connector as mysql
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()
senha = os.getenv("DB_PASSWORD")

def consultar_todo_estoque():
    try:
        conexao = mysql.connect(host="localhost", user="root", password=senha, database="loja")
        cursor = conexao.cursor(buffered=True)
    except mysql.Error as erro:
            print(f"Erro no MySQL: {erro}. Configure a senha no arquivo (.env)")

    consulta = 'SELECT nome_produto, valor_produto, estoque, codigo FROM loja'
    cursor.execute(consulta)
    resultados = cursor.fetchall()

    if resultados:
        print("\nProduto | Valor | Estoque | Codigo:")
        for linha in resultados:
            print(linha[0], ", ", linha[1], ", ", linha[2], ", ", linha[3])
    else:
        print("Banco de dados vazio\n")

    salvar = input("Deseja salvar as informacoes do estoque em um arquivo .TXT (s para sim): ")
    if salvar == 's':
        salvar_arquivo()

    cursor.close()
    conexao.close()

def consulta_codigo():
    try:
        conexao = mysql.connect(host="localhost", user="root", password=senha, database="loja")
        cursor = conexao.cursor(buffered=True)
    except mysql.Error as erro:
            print(f"Erro no MySQL: {erro}")

    codigo = input("Digite o codigo do produto que deseja buscar: ")
    consulta = 'SELECT * FROM loja WHERE codigo = %s'
    cursor.execute(consulta, (codigo,))
    resultados = cursor.fetchone()

    if resultados:
        print("\nProduto | Valor | Estoque | Codigo:")
        print(resultados[0], ", ", resultados[1], ", ", resultados[2], ", ", resultados[3])
    else:
        print("Codigo nao encontrado no sistema\n")

    cursor.close()
    conexao.close()


def salvar_arquivo():
    try:
        conexao = mysql.connect(host="localhost", user="root", password=senha, database="loja")
        cursor = conexao.cursor(buffered=True)

    except mysql.Error as erro: \
            print(f"Erro no MySQL: {erro}")

    positivo = "SELECT nome_produto, valor_produto, estoque, codigo FROM loja"
    cursor.execute(positivo)
    salvamento = cursor.fetchall()
    if salvamento:
        nome_base = "estoque atual"
        extensao = ".txt"
        contador = 1
        agora = datetime.now().strftime("%d%m%y%H%M%S")
        nome_final = f"{nome_base}{agora}{extensao}"

        while os.path.exists(nome_final): #evita que dados sejam sobrescritos
            nome_final = f"{nome_base}_{contador}{extensao}"
            contador += 1

        with open(nome_final, 'w', newline='', encoding='utf-8') as arquivo:
            arquivo.write("Produto | Valor | Estoque | Codigo:\n")
            for linha in salvamento:
                texto_linha = f"{linha[0]} | {linha[1]} | {linha[2]} | {linha[3]}\n"
                arquivo.write(texto_linha)
            print("Arquivo TXT criado com sucesso!")
    cursor.close()
    conexao.close()