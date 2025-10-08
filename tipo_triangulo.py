# tipo_triangulo.py

def verificar_tipo_triangulo():
    """
    Lê os lados de um triângulo (A, B, C) e classifica-o em:
    Retângulo, Obtusângulo ou Acutângulo.
    """
    print("--- Classificador de Tipo de Triângulo ---")
    
    # 1. Ler os três lados do triângulo
    try:
        lado_a = float(input("Digite o comprimento do lado A: "))
        lado_b = float(input("Digite o comprimento do lado B: "))
        lado_c = float(input("Digite o comprimento do lado C: "))

        if lado_a <= 0 or lado_b <= 0 or lado_c <= 0:
            print("Os lados do triângulo devem ser valores positivos. Por favor, digite valores válidos.")
            return
            
    except ValueError:
        print("Entrada inválida. Por favor, digite números para os lados.")
        return

    # Ordem decrescente dos lados para facilitar a comparação A² com B²+C²
    # A maior lado sempre será o que testamos como 'hipotenusa'
    lados = sorted([lado_a, lado_b, lado_c], reverse=True)
    a_quadrado = lados[0] ** 2
    b_quadrado_mais_c_quadrado = (lados[1] ** 2) + (lados[2] ** 2)

    print(f"Com os lados {lados[0]:.2f}, {lados[1]:.2f} e {lados[2]:.2f}:")

    # Primeiro, verificar se os lados formam um triângulo
    # A soma de dois lados deve ser maior que o terceiro lado
    if not (lados[0] < lados[1] + lados[2]):
        print("Os lados dados NÃO formam um triângulo válido.")
    else:
        # 2. Classificar o triângulo
        # Devido a imprecisões de ponto flutuante, é bom usar uma pequena margem (epsilon)
        epsilon = 0.001 
        
        if abs(a_quadrado - b_quadrado_mais_c_quadrado) < epsilon:
            print("Este é um triângulo RETÂNGULO (A² = B² + C²)")
        elif a_quadrado > b_quadrado_mais_c_quadrado:
            print("Este é um triângulo OBTUSÂNGULO (A² > B² + C²)")
        else: # a_quadrado < b_quadrado_mais_c_quadrado
            print("Este é um triângulo ACUTÂNGULO (A² < B² + C²)")
            
    print("--------------------------------------------")

# Chama a função principal quando o script é executado
if __name__ == "__main__":
    verificar_tipo_triangulo()