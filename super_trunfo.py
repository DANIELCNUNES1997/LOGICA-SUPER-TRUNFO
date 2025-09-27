class Carta:
    def __init__(self, nome, atributos):
        self.nome = nome
        self.atributos = atributos  # Ex: {"força": 80, "velocidade": 60, "inteligência": 70}

def comparar(cartas, atributo_escolhido):
    carta1, carta2 = cartas
    valor1 = carta1.atributos.get(atributo_escolhido, 0)
    valor2 = carta2.atributos.get(atributo_escolhido, 0)

    print(f"\nComparando atributo: {atributo_escolhido.upper()}")
    print(f"{carta1.nome}: {valor1} vs {carta2.nome}: {valor2}")

    if valor1 > valor2:
        print(f"🏆 {carta1.nome} venceu!")
    elif valor2 > valor1:
        print(f"🏆 {carta2.nome} venceu!")
    else:
        print("🤝 Empate!")

# Exemplo de uso
if __name__ == "__main__":
    carta_a = Carta("Dragão", {"força": 90, "velocidade": 70, "inteligência": 60})
    carta_b = Carta("Fênix", {"força": 85, "velocidade": 80, "inteligência": 65})

    comparar([carta_a, carta_b], "velocidade")
Implementa lógica básica do jogo Super Trunfo

