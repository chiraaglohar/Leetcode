import numpy as np

class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.period = n
        self.discount_multiplier = (100.0 - discount) / 100.0
        self.customer_count = 0

        # Dense catalog price vector p in R^201 indexed directly by product ID (1..200)
        self.price_vector = np.zeros(201, dtype=np.float64)
        self.price_vector[np.asarray(products, dtype=np.int32)] = prices        

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1

        # Sparse-gather active prices p_S and compute inner product <p, q_t> = p_S^T @ a
        active_prices = self.price_vector[np.asarray(product, dtype=np.int32)]
        quantities = np.asarray(amount, dtype=np.float64)
        subtotal = float(active_prices @ quantities)

        if self.customer_count % self.period == 0:
            return subtotal * self.discount_multiplier
        return subtotal        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)