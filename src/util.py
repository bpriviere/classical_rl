
import matplotlib.pyplot as plt


def plot_rewards(trajs, save_path=None):
    rewards = [sum(step[2] for step in traj) for traj in trajs]
    plt.figure(figsize=(8, 5))
    plt.plot(rewards)
    plt.xlabel("Episode")
    plt.ylabel("Total Reward")
    plt.title("Total Reward per Episode")
    if save_path:
        plt.savefig(save_path)
    else:
        plt.show()
