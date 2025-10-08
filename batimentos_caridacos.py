# batimentos_cardiacos.py

def calcular_batimentos():
    """
    Calcula e escreve quantas vezes o coração de uma pessoa baterá
    com base em sua idade.
    """
    print("--- Calculadora de Batimentos Cardíacos ---")
    
    # 1. Ler a idade da pessoa
    try:
        idade = int(input("Digite a idade da pessoa (em anos): "))
        if idade < 0:
            print("A idade não pode ser negativa. Por favor, digite um valor válido.")
            return
    except ValueError:
        print("Entrada inválida. Por favor, digite um número inteiro para a idade.")
        return

    # 2. Definir as considerações/constantes
    SEGUNDOS_POR_MINUTO = 60
    MINUTOS_POR_HORA = 60
    HORAS_POR_DIA = 24
    DIAS_POR_ANO = 365.25 # Considera anos bissextos

    # 3. Calcular o número total de segundos de vida
    # Primeiro, converte idade para dias, depois para horas, minutos e segundos.
    segundos_por_ano = DIAS_POR_ANO * HORAS_POR_DIA * MINUTOS_POR_HORA * SEGUNDOS_POR_MINUTO
    segundos_de_vida = idade * segundos_por_ano

    # 4. Calcular o número total de batimentos
    # Assumindo 1 batimento por segundo
    batimentos_totais = segundos_de_vida * 1 

    # 5. Escrever o resultado
    print(f"Considerando 1 batimento por segundo:")
    print(f"O coração de uma pessoa de {idade} anos baterá aproximadamente {int(batimentos_totais):,} vezes.")
    print("-------------------------------------------")

# Chama a função principal quando o script é executado
if __name__ == "__main__":
    calcular_batimentos()