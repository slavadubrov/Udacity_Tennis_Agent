import unittest

import numpy as np

from ddpg_agent import Agent


class CheckpointTests(unittest.TestCase):
    def test_saved_weights_load_and_give_actions_in_range(self):
        agent = Agent(state_size=24, action_size=2, n_agents=2, random_seed=7)
        agent.load()
        actions = agent.act(np.zeros((2, 24)), add_noise=False)
        self.assertEqual(actions.shape, (2, 2))
        self.assertLessEqual(abs(actions).max(), 1)
