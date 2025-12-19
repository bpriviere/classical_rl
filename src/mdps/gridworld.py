
from mdps.mdp import MDP
import gymnasium as gym
import numpy as np
import matplotlib.pyplot as plt


class Gridworld(MDP):
    def __init__(self, grid_size=(5, 5)):
        super(Gridworld, self).__init__()
        self.grid_size = grid_size
        self.action_space = gym.spaces.Discrete(4)  # Up, Down, Left, Right
        self.observation_space = gym.spaces.Box(low=0, high=max(grid_size), shape=(2,), dtype=int)
        self.state = (0, 0)  # Starting position
        self.goal_state = (grid_size[0] - 1, grid_size[1] - 1)

    def step(self, action):
        x, y = self.state
        if action == 0 and y < self.grid_size[1] - 1:  # Up
            y += 1
        elif action == 1 and y > 0:  # Down
            y -= 1
        elif action == 2 and x > 0:  # Left
            x -= 1
        elif action == 3 and x < self.grid_size[0] - 1:  # Right
            x += 1

        self.state = (x, y)
        reward = -1  # Example reward structure
        done = (self.state == self.goal_state)  # Goal state
        info = {}
        return self.state, reward, done, info

    def get_states(self):
        states = []
        for x in range(self.grid_size[0]):
            for y in range(self.grid_size[1]):
                states.append((x, y))
        return states
    
    def get_actions(self):
        return [0, 1, 2, 3]

    def reset(self):
        self.state = (0, 0)
        return self.state

    def render(self, mode='human'):
        fig, ax = plt.subplots(figsize=(5, 5))
        ax.set_xlim(-0.5, self.grid_size[0] - 0.5)
        ax.set_ylim(-0.5, self.grid_size[1] - 0.5)
        ax.set_xticks(np.arange(-0.5, self.grid_size[0], 1))
        ax.set_yticks(np.arange(-0.5, self.grid_size[1], 1))
        ax.grid(True)
        # Draw agent
        ax.plot(self.state[0], self.state[1], "ro", markersize=20, label="Agent")
        # Draw goal
        ax.plot(self.goal_state[0], self.goal_state[1], "gs", markersize=20, label="Goal")
        ax.set_aspect('equal')
        ax.legend()
        plt.tight_layout()
        return fig, ax

    def plot_trajs(self, trajs, save_path=None):
        fig, ax = plt.subplots(figsize=(5, 5), ncols=2, nrows=1, squeeze=False)
        for traj in trajs:
            states = np.array([step[0] for step in traj])
            ax[0,0].plot(states[:, 0])
            ax[0,1].plot(states[:, 1])
        ax[0,0].set_title("X Position over Time")
        ax[0,0].set_xlabel("Time Step")
        ax[0,0].set_ylabel("X Position")
        ax[0,1].set_title("Y Position over Time")
        ax[0,1].set_xlabel("Time Step")
        ax[0,1].set_ylabel("Y Position")
        plt.tight_layout()
        if save_path:
            plt.savefig(save_path)
        plt.show()

    def close(self):
        plt.close()