

class Algorithm:
    def initialize(self, mdp):
        raise NotImplementedError("This method should be overridden by subclasses.")

    def select_action(self, state):
        raise NotImplementedError("This method should be overridden by subclasses.")

    def update(self, state, action, reward, next_state, done):
        raise NotImplementedError("This method should be overridden by subclasses.")