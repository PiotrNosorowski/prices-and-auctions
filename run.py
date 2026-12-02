from bertrand import BertrandMarket
from q_learn import Qlearner
import numpy as np
from collections import Counter


def play_round(market, agent_a, agent_b, mode="async"):
    
    # action choice first
    a_price_idx = agent_a.act()     # act() returns indices 
    b_price_idx = agent_b.act()

    a_price = market.prices[a_price_idx]  # returns prices based on loaded idx
    b_price = market.prices[b_price_idx]

    if mode == "async":

        a_profit, b_profit = market.step(a_price, b_price)   # profits return
        
        agent_a.update(a_price_idx, a_profit)   # no return, just update
        agent_b.update(b_price_idx, b_profit)

    elif mode == "sync":
        a_profit_vector = []
        b_profit_vector = []

        for p in market.prices:
        
            a_profit = market.profit(p, b_price)
            b_profit = market.profit(p, a_price)

            a_profit_vector.append(a_profit)
            b_profit_vector.append(b_profit)

        agent_a.update_all(a_profit_vector)   # no return, just update
        agent_b.update_all(b_profit_vector)

    else:
        raise ValueError(f"unknown mode: {mode}")

    return a_price_idx, b_price_idx    # returning the indices, so the history can be recorded


def train(market, agent_a, agent_b, n_rounds, mode="async"):
    history = []
    for _ in range(n_rounds):
        a_price_idx, b_price_idx = play_round(market, agent_a, agent_b, mode)
        ab_price_indices = (a_price_idx, b_price_idx)
        history.append(ab_price_indices)

    return history             # returns a list of indices


def run_sessions(market, n_seeds, n_rounds, mode="async"):
    results = []

    for s in range(n_seeds):
        agent_a = Qlearner(n_actions=len(market.prices), seed=2*s)
        agent_b = Qlearner(n_actions=len(market.prices), seed=2*s+1)   # must be a different seed
        train(market, agent_a, agent_b, n_rounds, mode)
        a_high_idx, b_high_idx = np.argmax(agent_a.q), np.argmax(agent_b.q)
        ab_highs = (a_high_idx, b_high_idx)
        results.append(ab_highs)

    return results


if __name__ == "__main__":
    market = BertrandMarket(prices=[1, 2, 3], cost=0, market_size=1)
    
    for mode in ["async", "sync"]:
        results = run_sessions(market, n_seeds=10, n_rounds=10000, mode=mode)
        print(mode, Counter(results))

          