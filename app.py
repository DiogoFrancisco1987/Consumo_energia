

print ("\n") # pula uma linha para separar o programa que vai iniciar do que estava antes no terminal

print("CALCULADORA DE CONSUMO DE KW/H DE EQUIPAMENTOS") # Título do programa

print("\n")

'''
A função valo_de_entrda, serve: 
    - para impedir que o usuário coloque valor igual ou abaixo de zero
    - para impedir queu o usário digite letras onde é para ser sigitado somente números
    - arrumar a formatação de casa decimais caso o usuário digite virgula ao invés de ponto
'''
def valor_de_entrada (mensagem):
    while True:
        valor_recebido = input (mensagem).strip().replace(",",".") # converte a casa decimal que foi lido de virgula para ponto
        # o input ficou aqui dentro do while para que o usuário possa tentar inserir um valor diferente
        
        try:
            valor_para_calculo = float (valor_recebido) #  tenta converter o que foi lido para float

            if valor_para_calculo <= 0: # verifica se o valor é menorou igual a zero
                print ("Insira um valor acima de zero.")
            else:
                return valor_para_calculo # Sai da função com o valor correto
        
        except ValueError: # se não conseguir converter para float vai gerar o value error
            print ("Digite apenas números!")

'''
A função abaixo muda a formatação do número de ponto para vírgula para identificar as casas decimais
'''
def formatar_para_exibir(variavel):
    return f"{variavel:.2f}".replace(".",",") 


#entradas

nome_do_aparelho = input("Por favor digite o nome do aparelho: ")

potencia = valor_de_entrada ("Qual a potência do aparelho em Watts? ")

horas_de_consumo = valor_de_entrada("Qual o tempo médio em horas que o aparelho fica ligado durante o dia? ")

# Processamento
consumo_mensal = (potencia * horas_de_consumo * 30) / 1000

custo_do_aparelho = consumo_mensal * 0.75


consumo_mensal_formatado = formatar_para_exibir (consumo_mensal) # linha apenas para trocar ponto pela virgula do número

custo_do_aparelho_formatado = formatar_para_exibir(custo_do_aparelho) # linha apenas para trocar ponto pela virgula do número

#Saída

print("\n")

print("RESULTADO DA SUA CONSULTA")

print("\n")

print (f"Seu(a) {nome_do_aparelho.upper()} tem um consumo estimado de {consumo_mensal_formatado} Kwh/mês.")
print (f"Você irá pagar aproximadamente R$ {custo_do_aparelho_formatado} pelo uso desse aparelho no mês.")

print("\n")