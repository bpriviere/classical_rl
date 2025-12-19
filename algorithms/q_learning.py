
from algorithms.algorithm import Algorithm


class Q_Learning(Algorithm):
    def __init__(self, alpha: float, gamma: float, epsilon: float):
        super().__init__(alpha, gamma, epsilon)
        self.q_table = {}

    def update(self, state, action, reward, next_state, done):
        best_next_action = self.get_best_action(next_state)
        td_target = reward + self.gamma * self.q_table[next_state][best_next_action] * (1 - done)
        td_delta = td_target - self.q_table[state][action]
        self.q_table[state][action] += self.alpha * td_delta

    def get_best_action(self, state):
        return max(self.q_table[state], key=self.q_table[state].get)