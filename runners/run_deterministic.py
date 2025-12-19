
import algorithms
import mdps 

def run_deterministic(mdp: mdps.MDP, algorithm: algorithms.Algorithm, num_episodes: int):
    algorithm.initialize(mdp)
    trajs = []
    for episode in range(num_episodes):
        state = mdp.reset()
        done = False
        total_reward = 0
        traj = []
        while not done:
            action = algorithm.select_action(state)
            next_state, reward, done, info = mdp.step(action)
            algorithm.update(state, action, reward, next_state, done)
            state = next_state
            total_reward += reward
            traj.append((state, action, reward, next_state, done))
        print(f"Episode {episode + 1}: Total Reward: {total_reward}")
        trajs.append(traj)
    mdp.close()
    return trajs
