#  Python

## Visão Geral
Python é uma linguagem multiparadigma e com um ecossistema muito rico, o que o torna uma linguagem bem versátil.

## Armazenamento de Dados
### Variaveis
    Quando você atribuí um valor a um nome, chama-se variável.
```python
nome = "buster"
```
    Em python você não precisa atribuir o tipo do valor antes (como é no C#).
    
### Listas
    Atribui mais de um valor a um nome.
```python
nomes = ["roberto", "claudio", "carlos"]
```
    A indexação (ato de acessar um elemento usando um identificador) das listas é organizada a partir de 0, 1, 2...
```python
print(nomes[2]) # claudio
```
    Colchetes "[]" são sempre usadas para indexação e fatiamento (listas, tuplas, strings, dictionaries...)

### Dictionaries
    É uma estrutura de dados que armazena valores em pares de "chave: valor", isso permite acessar cada item diretamente por um nome em vez de posição numérica como nas listas.
```python
animal = {
    "nome": "Buster",
    "especie": "Cachorro",
    "raça": "Golden Retriver",
}
print(animal["nome"])   # Buster
```
### Classes
    Uma classe é um molde usado para criar objetos que agrupam dados e comportamentos (parâmetros e métodos).

```python
class Exemplo:
    def __init__(self,a,b,c) #parâmetros
        self.a = a
        self.b = b
        self.c = c
    def comportamento(self): # método
        print("acontecimento")
```
    É possivel ter classes herditárias. Elas compartilharão os mesmos parâmetros e métodos.
```python
class Teste(Exemplo):
    pass
```
    O super() permite compartilhar um parâmetro ou método de uma classe para outra quando hereditárias.
```python
class Teste(Exemplo):
    def __init__(self, a, b, c, d)
        super().__init__(a, b, c)   # Os parâmetros são da classe "exemplo"
        self.d = d
    def acontecimento() 
        super().comportamento() 
        print("execução") 
```
