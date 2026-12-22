import unittest

from app import app as swarm_app
from flask_app import app as research_app


class RenderStartupSmokeTests(unittest.TestCase):
    def test_swarm_node_health(self):
        response = swarm_app.test_client().get("/healthz")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "ok")

    def test_research_node_health_and_safe_default(self):
        response = research_app.test_client().get("/healthz")
        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        self.assertEqual(payload["status"], "ok")
        self.assertFalse(payload["research_enabled"])

    def test_research_node_status_endpoint(self):
        response = research_app.test_client().get("/status")
        self.assertEqual(response.status_code, 200)
        self.assertIn("target_focus", response.get_json())


if __name__ == "__main__":
    unittest.main()
