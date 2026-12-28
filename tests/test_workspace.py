import unittest
from unittest.mock import patch

from workspace_utils import keep_awake


class WorkspaceTests(unittest.TestCase):
    def test_local_iteration_needs_no_metadata_or_keep_alive_request(self):
        with (
            patch.dict("os.environ", {}, clear=True),
            patch("requests.sessions.Session.request") as request,
        ):
            self.assertEqual(list(keep_awake(range(3))), [0, 1, 2])
            request.assert_not_called()
