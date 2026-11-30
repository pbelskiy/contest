class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.d = {p: s for p, s in zip(products, prices)}
        self.i = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.i += 1

        bill = 0

        for p, t in zip(product, amount):
            bill += self.d[p]*t

        if self.i % self.n == 0:        
            return bill * ((100 - self.discount) / 100)

        return bill

