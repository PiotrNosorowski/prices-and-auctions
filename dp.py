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
    _pairs = []
    for i in range(len(table)):
        for j in range(len(table)):
            candidate = (i,j)
            if i in best_response(table, j) and j in best_response(table, i): # as both players must be considered
                _pairs.append(candidate)

    return _pairs             # returns list of tuples

def monopoly_pair(table):
    best_pair_sum = 0
    for i in range(len(table)):
        for j in range(len(table)):
            
            pair_sum = table[i][j] + table[j][i]
            best_pair_sum = max(pair_sum, best_pair_sum)
            if pair_sum == best_pair_sum:
                best_pair = (i,j)
        
    return best_pair         # returns one tuple
                             


if __name__ == "__main__":
    market = BertrandMarket(prices=[1, 2, 3], cost=0, market_size=1)
    table = market.profit_table()
    print(best_response(table, 2))
    print(nash_pairs(table))


