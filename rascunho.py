"""
Esse arquivo de rascunho foi uma tenativa de fazer a atividade, não consegui por ter declarado uma função, não sei se da pra fazer dessa forma porém não consegui

"""


def add_products():
    products = [
        {"nome": "Laptop", "preço": 1000, "quantity": 10},
        {"nome": "Smartphone", "preço": 500, "quantity": 25},
        {"nome": "Tablet", "preço": 300, "quantity": 15},
    ]
    """
    for product in products:
        print(f"Produto Adicionado: {product['nome']}, Preço: {product['preço']}, Quantidade: {product['quantity']}")
    """
    return [product['nome'] for product in products]