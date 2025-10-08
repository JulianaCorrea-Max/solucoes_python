# cilindro.py
import math # Importa o módulo math para ter acesso a PI

def calcular_cilindro():
    """
    Lê o raio e a altura de um cilindro e calcula seu volume e área.
    """
    print("--- Calculadora de Volume e Área de um Cilindro ---")
    
    # 1. Ler o raio e a altura
    try:
        raio = float(input("Digite o raio do cilindro: "))
        altura = float(input("Digite a altura do cilindro: "))
        
        if raio <= 0 or altura <= 0:
            print("O raio e a altura devem ser valores positivos. Por favor, digite valores válidos.")
            return
            
    except ValueError:
        print("Entrada inválida. Por favor, digite números para o raio e a altura.")
        return

    # 2. Definir PI
    pi = math.pi # Usa o valor de PI do módulo math

    # 3. Calcular Volume
    # Volume = pi * raio^2 * altura
    volume = pi * (raio ** 2) * altura

    # 4. Calcular Área
    # Área = 2 * pi * raio * (altura + raio)
    area = 2 * pi * raio * (altura + raio)

    # 5. Escrever os resultados
    print(f"Para um cilindro com raio {raio:.2f} e altura {altura:.2f}:")
    print(f"Volume: {volume:.2f} unidades cúbicas")
    print(f"Área: {area:.2f} unidades quadradas")
    print("---------------------------------------------------")

# Chama a função principal quando o script é executado
if __name__ == "__main__":
    calcular_cilindro()