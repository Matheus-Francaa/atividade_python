"""
Professor na parte de inserção e remoção dos produtos, eu fiz tudo aqui dentro do sistema mesmo, não consegui entender muito bem a logica de pedir os dados com dicionario, e a remoção eu deletei algumas partes de cada dicionario.

Na soma eu tive que declarar os preços manualmente por que não consegui puxar direto do dicionario também.

"""

product = {
    "nome": "Laptop",
    "preço": 1000,
    "quantity": 10
}
product2 = {
    "nome": "Smartphone",
    "preço": 500,
    "quantity": 20
}

print(product)
print(product.get("nome"))
print(product2)
print(product2.get("nome"))
del product2["quantity"]
print(product2)

product["local"] = "Brasília"
product["vendedor"] = "Carlos"

print(product)

del product["local"]
print(product)

preço1 = 1000
preço2 = 500
print(f"O valor total do estoque é {preço1 + preço2}")