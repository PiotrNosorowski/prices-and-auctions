import numpy as np


class BertrandMarket:
    def __init__(self, prices, cost, market_size):
        self.prices = prices
        self.cost = cost
        self.market_size = market_size

    def profit(self, my_price, rival_price):
        quantity = 0
        if my_price > rival_price:
            quantity = 0

        elif my_price < rival_price:
            quantity = self.market_size

        else:
            quantity = 0.5 * self.market_size

        return (my_price - self.cost) * quantity

    # checking given scenario from each player's perspective
    def step(self, price_a, price_b):
        profit_a = self.profit(price_a, price_b)
        profit_b = self.profit(price_b, price_a)

        return profit_a, profit_b

    def profit_table(self):      # mine vs rival's price
        profit_all = []
        for my_p in self.prices:
            profit_list = []
            for riv_p in self.prices:
                res = self.profit(my_p, riv_p)
                profit_list.append(res)
            profit_all.append(profit_list)
        return np.array(profit_all)



if __name__ == "__main__":
    market = BertrandMarket(prices=[1, 2, 3], cost=0, market_size=1)
    market.step(2, 3)