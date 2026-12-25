import json, unittest
import proxy
class TestProxy(unittest.TestCase):
    def test_cache_hit_avoids_second_fetch(self):
        calls = []
        def fake(url): calls.append(url); return json.dumps({"temp": 28}).encode()
        data, hit1 = proxy.fetch_json("https://example.test/x", opener=fake)
        data2, hit2 = proxy.fetch_json("https://example.test/x", opener=fake)
        self.assertFalse(hit1); self.assertTrue(hit2); self.assertEqual(len(calls), 1); self.assertEqual(data["temp"], 28)
    def test_urls(self):
        self.assertIn("latitude=23.21", proxy.weather_url(23.21, 72.68))
        self.assertEqual(proxy.github_url("tirthxoxo"), "https://api.github.com/users/tirthxoxo")
    def test_ttl_expiry(self):
        c = proxy.TTLCache(ttl=-1); c.set("k", 1); self.assertIsNone(c.get("k"))
if __name__ == "__main__": unittest.main()
