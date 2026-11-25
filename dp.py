from bertrand import BertrandMarket


def best_response(table, rival_index):
    column = table[:, rival_index]
    max_val = max(column)

    best = []
    for idx, val in enumerate(column):
        if val == max_val:
            best.append(idx)
    
    return best                   # returns a list of numbers (usually just one)

def nash_pairs(table):
    pass

def monopoly_pair(table):

    pass                         # returns one tuple


if __name__ == "__main__":
    market = BertrandMarket(prices=[1, 2, 3], cost=0, market_size=1)
    table = market.profit_table()
    print(best_response(table, 2))


