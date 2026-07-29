import pathlib
import re
import unittest

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "google_workspace" / "Code.gs"


class GoogleWorkspaceScriptSecurityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.source = SCRIPT.read_text(encoding="utf-8")

    def test_provider_response_bodies_never_enter_error_messages_or_logs(self) -> None:
        self.assertNotIn("text.slice(", self.source)
        self.assertNotRegex(
            self.source,
            re.compile(r"console\.error\([^;]*getContentText", re.DOTALL),
        )
        self.assertIn("Google API request failed with HTTP", self.source)
        self.assertIn("Airtable request failed with HTTP", self.source)
        self.assertIn("Google Chat webhook failed with HTTP", self.source)
        self.assertIn("Network error contacting Google API", self.source)
        self.assertIn("Network error contacting Airtable API", self.source)

    def test_error_sinks_apply_the_shared_redactor(self) -> None:
        self.assertGreaterEqual(self.source.count("safeErrorText_(error, config)"), 2)
        self.assertIn('"Last Error": safeErrorText_(errorText, config)', self.source)
        self.assertIn("text: safeErrorText_(text, config)", self.source)
        self.assertNotIn("throw error;", self.source)

    def test_network_calls_are_bound_to_approved_https_endpoints(self) -> None:
        for required_boundary in (
            "endpoint.startsWith(STAYZA.adminReportsApi)",
            "endpoint.startsWith(STAYZA.calendarApi)",
            "url.startsWith(`${STAYZA.airtableApi}/`)",
            'config.googleChatWebhookUrl.startsWith("https://chat.googleapis.com/")',
        ):
            with self.subTest(boundary=required_boundary):
                self.assertIn(required_boundary, self.source)

    def test_redactor_covers_configured_values_webhooks_and_query_tokens(self) -> None:
        for required_control in (
            "config && config.airtableToken",
            "config && config.googleChatWebhookUrl",
            "Google Chat webhook [REDACTED]",
            "access_token|api_key",
        ):
            with self.subTest(control=required_control):
                self.assertIn(required_control, self.source)

    def test_chat_transport_failures_cannot_replace_a_sanitized_error(self) -> None:
        match = re.search(
            r"function postChat_\(config, text\) \{(?P<body>.*?)\n\}",
            self.source,
            re.DOTALL,
        )
        self.assertIsNotNone(match)
        body = match.group("body") if match else ""
        self.assertIn("try {", body)
        self.assertIn("catch (_)", body)
        self.assertIn('console.error("Google Chat webhook transport failed")', body)
        self.assertNotIn("String(error)", body)


if __name__ == "__main__":
    unittest.main()
