from typing import TypeAlias, Self
Elemento: TypeAlias = tuple[int, int]
PESO = 0
VALOR = 1
#(Peso, Valor)

class Mochila:
    def __init__(self) -> None:
        self.elementos: list[Elemento] = []
        self.valor: int = 0
        self.peso: int = 0

    def agregar(self, elemento: Elemento) -> None:
        self.elementos.append(elemento)
        self.peso += elemento[PESO]
        self.valor += elemento[VALOR]

    def sacar(self) -> None:
        elemento = self.elementos.pop()
        self.peso -= elemento[PESO]
        self.valor -= elemento[VALOR]
    
    def reemplazar(self, otra: Self) -> None:
        self.elementos = list(otra.elementos)
        self.peso = otra.peso
        self.valor = otra.valor