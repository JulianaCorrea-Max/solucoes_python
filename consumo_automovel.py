# consumo_automovel.py

def calcular_consumo_medio():
    """
    Calcula o consumo médio de um automóvel (km/l).
    """
    print("--- Calculadora de Consumo Médio de Automóvel ---")
    
    # 1. Ler a distância percorrida e o volume de combustível consumido
    try:
        distancia = float(input("Digite a distância total percorrida (em km): "))
        volume_combustivel = float(input("Digite o volume de combustível consumido (em litros): "))
        
        if distancia <= 0:
            print("A distância percorrida deve ser um valor positivo. Por favor, digite um valor válido.")
            return
        if volume_combustivel <= 0:
            print("O volume de combustível deve ser um valor positivo. Por favor, digite um valor válido.")
            return
            
    except ValueError:
        print("Entrada inválida. Por favor, digite números para a distância e o volume.")
        return

    # 2. Calcular o Consumo Médio
    # Consumo Médio = Distância / Volume
    consumo_medio = distancia / volume_combustivel

    # 3. Escrever o resultado
    print(f"Com uma distância de {distancia:.2f} km e consumo de {volume_combustivel:.2f} litros:")
    print(f"O consumo médio do automóvel é de {consumo_medio:.2f} km/l.")
    print("----------------------------------------------------")

# Chama a função principal quando o script é executado
if __name__ == "__main__":
    calcular_consumo_medio()