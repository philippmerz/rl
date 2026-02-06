import random
from dataclasses import dataclass
from lib.environment import Environment, Lever


@dataclass
class Agent:
    rewards: list[float]
    avg_rewards: list[float]
    pulled_counts: list[int]

    def pull_lever(self, lever: int, levers: list[Lever]) -> float:
        self.pulled_counts[lever] += 1
        return random.gauss(levers[lever].mean, levers[lever].stddev)
        
    def select_epsilon_greedy(self, avg_rewards: list[float], epsilon: float):
        if random.random() < epsilon:
            return random.randint(0, len(avg_rewards) - 1)
        else:
            return avg_rewards.index(max(avg_rewards))

    def learn(self, num_iterations: int, epsilon: float, env: Environment):
        for _ in range(num_iterations):
            lever = self.select_epsilon_greedy(self.avg_rewards, epsilon)
            reward = self.pull_lever(lever, env.levers)

            # naive implementation: needs to maintain summed rewards, which loses precision for large # iterations
            # self.rewards[lever] += reward
            # self.avg_rewards[lever] = self.rewards[lever] / self.pulled_counts[lever]

            # more precise & uses standard update rule
            self.avg_rewards[lever] += (reward - self.avg_rewards[lever]) / self.pulled_counts[lever]
