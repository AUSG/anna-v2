import unittest
from unittest.mock import MagicMock

from features.bot_commands.handlers.simple_response import SimpleResponse
from test.fixtures.slack_events import create_sample_app_mention_event


class TestSimpleResponse(unittest.TestCase):
    def test_run(self):
        event = create_sample_app_mention_event("<@U01BN035Y6L>")
        mock_slack_client = MagicMock()
        sut = SimpleResponse(event, mock_slack_client)

        result = sut.handle_mention()

        mock_slack_client.send_message.assert_called_once()
        assert result is False
        assert (
            mock_slack_client.send_message.call_args.kwargs["msg"]
            == "앗, 잘못입력한 것 같아.\n나를 멘션하면서 help를 한 번 입력해봐!"
        )

    def test_run_by_text_not_empty(self):
        event = create_sample_app_mention_event("<@U01BN035Y6L> 안녕?")
        mock_slack_client = MagicMock()
        sut = SimpleResponse(event, mock_slack_client)

        result = sut.handle_mention()

        mock_slack_client.send_message.assert_called_once()
        assert result is False
        assert (
            mock_slack_client.send_message.call_args.kwargs["msg"]
            == "앗, 잘못입력한 것 같아.\n나를 멘션하면서 help를 한 번 입력해봐!"
        )
