import json
import threading
import unittest
from http.server import ThreadingHTTPServer
from urllib.error import HTTPError
from urllib.request import urlopen

from robot.app import Handler


class HTTPTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def test_health(self):
        with urlopen(self.base + "/health") as response:
            value = json.load(response)
            self.assertEqual(value["status"], "ok")

    def test_home(self):
        with urlopen(self.base + "/") as response:
            value = json.load(response)
            self.assertEqual(value["message"], "Robot control system")

    def test_not_found(self):
        with self.assertRaises(HTTPError) as caught:
            urlopen(self.base + "/invalid")
        self.assertEqual(caught.exception.code, 404)
