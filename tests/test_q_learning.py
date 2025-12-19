
from mdps.gridworld import Gridworld
from algorithms.q_learning import Q_Learning
from runners.run_episodic import run_episodic
import util 


if __name__ == "__main__":
    gridworld = Gridworld(grid_size=(5, 5))
    q_learning = Q_Learning(alpha=0.1, gamma=0.9, epsilon=0.1)
    trajs = run_episodic(gridworld, q_learning, num_episodes=1000)
    util.plot_rewards(trajs, save_path="figs/gridworld_q_learning_rewards.png")
    gridworld.plot_trajs(trajs, save_path="figs/gridworld_q_learning_trajectories.png")
    fig, ax = gridworld.render()
    q_learning.render_policy(ax)
    fig.savefig("figs/gridworld_q_learning_policy.png")