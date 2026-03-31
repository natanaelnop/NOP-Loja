import consulta
import mysql.connector as mysql
import menu
import os
from dotenv import load_dotenv

load_dotenv()
senha = os.getenv("DB_PASSWORD")

def abastecer():
    try:
        conexao = mysql.connect(host="localhost", user="root", password=senha, database="loja")
        cursor = conexao.cursor(buffered=True)
    except mysql.Error as erro:
            print(f"Erro no MySQL: {erro}. Configure a senha no arquivo (.env)")

    pergunta = input("Sabe o codigo do produto a ser abastecido? s para sim, qualquer tecla para nao").strip().lower()
    if pergunta == 's':
        codigo = input("Digite o codigo do produto: ")
        add = input("Digite a quantidade a ser acrescentada ao estoque do produto: ")

        verificar = 'SELECT codigo FROM loja WHERE codigo = %s'
        cursor.execute(verificar, (codigo,))
        resultados = cursor.fetchone()
        if resultados:
            estoque_atual = 'SELECT estoque FROM loja WHERE codigo = %s'
            cursor.execute(estoque_atual, (codigo,))
            estoque_atual_resposta = cursor.fetchone()

            valor_antigo = estoque_atual_resposta[0]
            novo_estoque = valor_antigo + int(add)

            atualizar_estoque = 'UPDATE loja SET estoque = %s WHERE codigo = %s'
            cursor.execute(atualizar_estoque,(novo_estoque, codigo))
            conexao.commit()

            print("Estoque atualizado! Novo estoque do produto de codigo %s: %s"%(codigo,novo_estoque))

    else:
        consulta.consultar_todo_estoque()
        codigo = input("\nDigite o codigo do produto: ")
        add = input("Digite a quantidade a ser acrescentada ao estoque do produto: ")

        verificar = 'SELECT codigo FROM loja WHERE codigo = %s'
        cursor.execute(verificar, (codigo,))
        resultados = cursor.fetchone()
        if resultados:
            estoque_atual = 'SELECT estoque FROM loja WHERE codigo = %s'
            cursor.execute(estoque_atual, (codigo,))
            estoque_atual_resposta = cursor.fetchone()

            valor_antigo = estoque_atual_resposta[0]
            novo_estoque = valor_antigo + int(add)

            atualizar_estoque = 'UPDATE loja SET estoque = %s WHERE codigo = %s'
            cursor.execute(atualizar_estoque, (novo_estoque, codigo))
            conexao.commit()

            print("Estoque atualizado! Novo estoque do produto de codigo %s: %s" % (codigo, novo_estoque))

    cursor.close()
    conexao.close()