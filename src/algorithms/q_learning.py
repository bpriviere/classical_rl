
from algorithms.algorithm import Algorithm
import numpy as np 

class Q_Learning(Algorithm):
    def __init__(self, alpha: float, gamma: float, epsilon: float, seed: int = 42):
        super().__init__()
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon
        self.rng = np.random.default_rng(seed)
        self.q_table = {}
    
    def initialize(self, mdp):
        self.actions = mdp.get_actions()
        for state in mdp.get_states():
            self.q_table[state] = {a: 0.0 for a in self.actions}

    def select_action(self, state):
        if self.rng.random() < self.epsilon:
            return self.rng.choice(self.actions)
        return self.get_best_action(state)

    def update(self, state, action, reward, next_state, done):
        best_next_action = self.get_best_action(next_state)
        td_target = reward + self.gamma * self.q_table[next_state][best_next_action] * (1 - done)
        td_delta = td_target - self.q_table[state][action]
        self.q_table[state][action] += self.alpha * td_delta

    def get_best_action(self, state):
        return max(self.q_table[state], key=self.q_table[state].get)

    def render_policy(self, ax):
        policy_grid = np.zeros((len(self.q_table), len(self.actions)))
        for i, state in enumerate(self.q_table):
            best_action = self.get_best_action(state)
            policy_grid[i, best_action] = 1
        ax.imshow(policy_grid, cmap='hot', interpolation='nearest')