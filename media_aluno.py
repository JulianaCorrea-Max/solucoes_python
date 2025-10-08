# media_aluno.py

def calcular_media_aluno():
    """
    Calcula a média aritmética de 3 notas de um aluno e informa se ele foi Aprovado ou Reprovado.
    """
    print("--- Calculadora de Média do Aluno ---")
    
    # 1. Ler as 3 notas do aluno
    notas = []
    for i in range(1, 4): # Loop para ler 3 notas
        try:
            nota = float(input(f"Digite a {i}ª nota: "))
            if not (0 <= nota <= 10): # Assumindo notas de 0 a 10
                print("A nota deve ser entre 0 e 10. Por favor, digite um valor válido.")
                return
            notas.append(nota)
        except ValueError:
            print("Entrada inválida. Por favor, digite um número para a nota.")
            return

    # 2. Calcular a média aritmética
    # A soma de todas as notas dividida pelo número de notas (3)
    media = sum(notas) / len(notas)

    # 3. Mostrar a média e a mensagem de "Aprovado" ou "Reprovado"
    print(f"\nA média do aluno é: {media:.2f}")

    if media >= 6:
        print("Aprovado!")
    else:
        print("Reprovado!")
    print("-----------------------------------")

# Chama a função principal quando o script é executado
if __name__ == "__main__":
    calcular_media_aluno()