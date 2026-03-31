import mysql.connector as mysql
import menu, consulta
import os
from dotenv import load_dotenv

load_dotenv()
senha = os.getenv("DB_PASSWORD")

def vender():
    carrinho = []
    try:
        conexao = mysql.connect(host="localhost", user="root", password=senha, database="loja")
        cursor = conexao.cursor(buffered=True)
    except mysql.Error as erro:
        print(f"Erro no MySQL: {erro}. Configure a senha no arquivo (.env)")

    while True:
        pergunta = input("Sabe o codigo do produto a ser vendido? s para sim, qualquer tecla para nao, f para finalizar a venda").strip().lower()
        if pergunta == 'f':
            historico_venda(carrinho)
            break
        elif pergunta == 's':
            codigo_vendendo = input("Digite o codigo do produto a ser vendido: ")
            quant_prod_vendendo = int(input("Digite quantos produtos deste tipo estao sendo vendidos: "))

            estoque_atual = 'SELECT estoque FROM loja WHERE codigo = %s'
            cursor.execute(estoque_atual, (codigo_vendendo,))
            estoque_atual_resposta = cursor.fetchone()

            if estoque_atual_resposta[0] < quant_prod_vendendo:
                print("Quantidade em estoque insuficiente. Temos apenas %s unidades desse item"%(estoque_atual_resposta))
                break

            estoque_antigo = estoque_atual_resposta[0]
            novo_estoque = estoque_antigo - int(quant_prod_vendendo)

            atualizar_estoque = 'UPDATE loja SET estoque = %s WHERE codigo = %s'
            cursor.execute(atualizar_estoque, (novo_estoque, codigo_vendendo))
            conexao.commit()

            carrinho.append({'codigo': codigo_vendendo, 'qtd': quant_prod_vendendo})
            print("Venda realizada!\n")

        else:
            consulta.consultar_todo_estoque()

            codigo_vendendo = input("Digite o codigo do produto a ser vendido: ")
            quant_prod_vendendo = input("Digite quantos produtos deste tipo estao sendo vendidos: ")

            estoque_atual = 'SELECT estoque FROM loja WHERE codigo = %s'
            cursor.execute(estoque_atual, (codigo_vendendo,))
            estoque_atual_resposta = cursor.fetchone()

            estoque_antigo = estoque_atual_resposta[0]
            novo_estoque = estoque_antigo - int(quant_prod_vendendo)

            atualizar_estoque = 'UPDATE loja SET estoque = %s WHERE codigo = %s'
            cursor.execute(atualizar_estoque, (novo_estoque, codigo_vendendo))
            conexao.commit()

            carrinho.append({'codigo': codigo_vendendo, 'qtd': quant_prod_vendendo})
            print("Venda realizada!\n")

    cursor.close()
    conexao.close()

def historico_venda(carrinho):
    if not carrinho:
        print("Nenhum produto vendido nessa transacao")
        return
    print("\nResumo da Venda:")

    total_itens = 0
    for item in carrinho:
        print(f"Produto: {item['codigo']} | Qtd: {item['qtd']}")
        total_itens += int(item['qtd'])

    print(f"Total de itens vendidos: {total_itens}")