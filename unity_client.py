"""Open a separately installed Udacity Unity client only for simulation runs."""

from importlib import import_module
from typing import Protocol

import numpy as np


class Brain(Protocol):
    vector_action_space_size: int


class Observation(Protocol):
    agents: list[int]
    vector_observations: np.ndarray
    rewards: list[float]
    local_done: list[bool]


class Environment(Protocol):
    brain_names: list[str]
    brains: dict[str, Brain]

    def reset(self, train_mode: bool) -> dict[str, Observation]: ...
    def step(self, actions: np.ndarray) -> dict[str, Observation]: ...
    def close(self) -> None: ...


def open_environment(file_name: str) -> Environment:
    try:
        client = import_module("unityagents")
    except ModuleNotFoundError as error:
        if error.name != "unityagents":
            raise
        raise RuntimeError(
            "Unity simulation needs the Udacity unityagents 0.4 client. "
            "See the archived environment in README.md."
        ) from error
    return client.UnityEnvironment(file_name=file_name)
