"""Exercício 05.

Você é responsável por desenvolver um sistema de gestão de estoque para uma loja.
Crie uma classe chamada Produto que represente um item em estoque.
Cada produto deve ter um nome, um preço e uma quantidade disponível em estoque.

    Adicione métodos à classe Produto para aumentar e diminuir a quantidade em estoque.
    Adicione um método para calcular o valor total do estoque de um produto
    (preço * quantidade).

Crie dois produtos diferentes e realize algumas operações para demonstrar o
funcionamento do sistema.
"""


class Produto:
    def __init__(self, nome_produto: str, preco: float, qtd_estoque: int) -> None:
        self.nome_produto: str = nome_produto
        self.preco: float = preco
        self.qtd_estoque: int = qtd_estoque

    def adicionar_produto(self, saldo: int, qtd_produto: int):
        if saldo <= 0:
            self.qtd_estoque += qtd_produto

            print(
                f"\nProduto:{self.nome_produto}\n"
                f"Foi adicionado a quantidade de {qtd_produto}\n"
                f"Novo Estoque do {self.nome_produto} e {self.qtd_estoque}.\n",
            )

    def vender_produto(self, qtd_produto: int, total_venda=float):
        if self.qtd_estoque >= qtd_produto:
            self.qtd_estoque -= qtd_produto
            total_venda = qtd_produto * self.preco

            print(
                f"\nProduto:{self.nome_produto}\n"
                f"Foi vendido a quantidade de {qtd_produto}\n"
                f"O valor da venda foi {total_venda}\n"
                f"Novo Estoque do {self.nome_produto} e {self.qtd_estoque}.\n"
                "Venda realizada com sucesso!",
            )


camisa_polo = Produto(nome_produto="Camisa Polo Listrada", preco=59.99, qtd_estoque=0)

camisa_polo.adicionar_produto(saldo=0, qtd_produto=10)

camisa_polo.vender_produto(qtd_produto=4)
