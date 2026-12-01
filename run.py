from bertrand import BertrandMarket
from q_learn import Qlearner


def play_round(market, agent_a, agent_b):
    # action choice first
    a_price_idx = agent_a.act()     # act() returns indices 
    b_price_idx = agent_b.act()

    a_price = market.prices[a_price_idx]  # returns prices based on loaded idx
    b_price = market.prices[b_price_idx]

    a_profit, b_profit = market.step(a_price, b_price)   # profits return

    agent_a.update(a_price_idx, a_profit)   # no return, just update
    agent_b.update(b_price_idx, b_profit)

    return a_price_idx, b_price_idx    # returning the indices, so the history can be recorded


def train(market, agent_a, agent_b, n_rounds):
    history = []
    for _ in range(n_rounds):
        a_price_idx, b_price_idx = play_round(market, agent_a, agent_b)
        ab_price_indices = (a_price_idx, b_price_idx)
        history.append(ab_price_indices)

    return history             # returns a list of indices



if __name__ == "__main__":
    market = BertrandMarket(prices=[1, 2, 3], cost=0, market_size=1)
    agent_a = Qlearner(n_actions=3, seed=1)
    agent_b = Qlearner(n_actions=3, seed=2)
    history = train(market, agent_a, agent_b, 10000)
    print(agent_a.q, agent_b.q, history[-10:])