def calcular_variancia(numeros):
    if not numeros:
        return 0
    
    # 1. Calcula a média
    media = sum(numeros) / len(numeros)
    print(f"Média calculada: {media:.2f}")

    # 2. Faz cada número menos a média e eleva ao quadrado
    # 3. Soma tudo
    soma_quadrados = sum((x - media) ** 2 for x in numeros)
    
    # 4. Divide pela quantidade de números
    variancia = soma_quadrados / len(numeros)
    
    return variancia

def main():
    print("--- Calculadora de Variância Simples ---")
    try:
        entrada = input("Digite os números separados por espaço (ex: 10 20 30): ")
        # Converte a string de entrada em uma lista de floats
        numeros = [float(x) for x in entrada.split()]
        
        if not numeros:
            print("Nenhum número foi informado.")
            return

        resultado = calcular_variancia(numeros)
        
        print(f"\nResultados:")
        print(f"Quantidade de números: {len(numeros)}")
        print(f"Variância: {resultado:.2f}")

    except ValueError:
        print("Erro: Por favor, insira apenas números válidos.")

if __name__ == "__main__":
    main()
