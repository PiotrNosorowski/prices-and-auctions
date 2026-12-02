import numpy as np

class Qlearner:
    def __init__(self, n_actions, epsilon=1.0, epsilon_decay=0.999, seed=42):
        self.n_actions = n_actions
        self.q = np.zeros(n_actions)       # score table
        self.counts = np.zeros(n_actions)   # action choice count
        self.epsilon = epsilon
        self.epsilon_decay = epsilon_decay
        self.rand_num_gen = np.random.default_rng(seed)

    def act(self):
        u = self.rand_num_gen.random()
        if u < self.epsilon:
            return self.rand_num_gen.integers(self.n_actions)

        else:
            best_scores_idx = np.flatnonzero(self.q == self.q.max())   # returns indices
            if len(best_scores_idx) > 1:                               # could be more than one
                return self.rand_num_gen.choice(best_scores_idx)
            else:
                return best_scores_idx[0]

            # or simpler (without condition): return self.rand_num_gen.choice(best_scores_idx)

    # asynchronous, only one score updated
    def update(self, action, reward):
        self.counts[action] += 1
        learning_rate = 1 / self.counts[action]
        self.q[action] = self.q[action] + learning_rate * (reward - self.q[action])
        self.epsilon = self.epsilon * self.epsilon_decay

    # synchronous, all scores updated at once
    def update_all(self, rewards):
        self.counts += 1
        learning_rate = 1 / self.counts
        self.q = self.q + learning_rate * (rewards - self.q)
        self.epsilon = self.epsilon * self.epsilon_decay
        


