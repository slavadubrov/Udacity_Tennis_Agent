# Collaboration and Competition

Two rackets learn to keep a tennis ball in play, and one network controls both. It needed 1,249 episodes and 15 minutes
to reach the goal of the task, a mean score of 0.5 over 100 episodes.

This is my solution of project 3 of Udacity's Deep Reinforcement Learning Nanodegree. The
[DDPG](https://arxiv.org/abs/1509.02971) agent is the one from my
[Continuous Control](https://github.com/slavadubrov/Udacity_Continuous_Control) project, without a change. The simulation is
[Tennis](https://github.com/Unity-Technologies/ml-agents/blob/0.4.0/docs/Learning-Environment-Examples.md#tennis) from Unity ML-Agents.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/self-play.dark.svg">
  <img alt="One actor network moves both rackets, and the steps of both rackets go to one replay buffer" src="docs/diagrams/self-play.svg" width="840">
</picture>

![Two rackets keep a ball in play](https://user-images.githubusercontent.com/10624937/42135623-e770e354-7d12-11e8-998d-29fc74429ca2.gif)

*Trained rackets. The animation is from Udacity's [project page](https://github.com/udacity/deep-reinforcement-learning/tree/master/p3_collab-compet).*

## What is here

| File | Content |
| --- | --- |
| `ddpg_agent.py` | the agent: replay buffer, noise, the update of both networks |
| `model.py` | the actor and the critic, two hidden layers of 256 and 128 units each |
| `Tennis.ipynb` | the training run with its output |
| `checkpoint_actor.pth`, `checkpoint_critic.pth` | the weights after that run |
| [`report.md`](report.md) | algorithm, parameters, score plot, ideas for later |

## Ask the trained actor for moves

This part needs no Unity.

```sh
make setup
uv run python
```

```python
>>> import numpy as np
>>> from ddpg_agent import Agent
>>> agent = Agent(state_size=24, action_size=2, n_agents=2, random_seed=7)
>>> agent.load()
>>> agent.act(np.zeros((2, 24)), add_noise=False).shape
(2, 2)
```

A racket sends 24 numbers: position and speed of itself and of the ball in the last 3 frames. An action is 2 numbers
between −1 and 1: move toward or away from the net, and jump.

## Train it again

1. Download the simulation:
   [Linux](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P3/Tennis/Tennis_Linux.zip),
   [Linux without a screen](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P3/Tennis/Tennis_Linux_NoVis.zip),
   [macOS](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P3/Tennis/Tennis.app.zip),
   [Windows](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P3/Tennis/Tennis_Windows_x86_64.zip).
2. Install the Python client `unityagents` 0.4. The original one needs Python 3.6. The copy in
   [drlnd-banana-navigation](https://github.com/slavadubrov/drlnd-banana-navigation/tree/master/python) is changed for
   Python 3.12 and newer. It is tested with a fake simulation only.
3. Set the path of the simulation in `Tennis.ipynb` and run the notebook.

The run in the notebook used Python 3.6. The
[original instructions](https://github.com/slavadubrov/Udacity_Tennis_Agent/blob/303115b0f25b6c9d8d8309c2840c2743fb17580b/README.md) and
[package versions](https://github.com/slavadubrov/Udacity_Tennis_Agent/blob/303115b0f25b6c9d8d8309c2840c2743fb17580b/requirements.txt) are in the history.

## Development

`make check` runs Ruff, Pyrefly, Skylos and the tests on Python 3.14. The oldest supported version is 3.12. `make help`
lists every target.

License: [MIT](LICENSE).
