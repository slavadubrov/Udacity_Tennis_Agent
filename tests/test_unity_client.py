import unittest
from unittest.mock import patch

from unity_client import open_environment


class UnityTests(unittest.TestCase):
    def test_missing_client_explains_which_version_to_use(self):
        with (
            patch.dict("sys.modules", {"unityagents": None}),
            self.assertRaisesRegex(RuntimeError, "unityagents 0.4"),
        ):
            open_environment("example")

    def test_selected_executable_is_passed_to_the_client(self):
        with patch("unity_client.import_module") as load:
            env = open_environment("example")
            load.assert_called_once_with("unityagents")
            load.return_value.UnityEnvironment.assert_called_once_with(
                file_name="example"
            )
            self.assertIs(env, load.return_value.UnityEnvironment.return_value)
