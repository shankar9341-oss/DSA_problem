class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.products = products
        self.prices = prices
        self.ids_i = {id: i for i, id in enumerate(products)}
        self.customer = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer += 1
        total = 0
        for id, amount in zip(product, amount):
            i = self.ids_i[id]
            price = self.prices[i]
            total += price * amount
        if self.customer == self.n:
            self.customer = 0
            return total * ((100 - self.discount) / 100)
        else:
            return total


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)