import unittest
from transform import weather_summary,github_summary,cache_key
class T(unittest.TestCase):
 def test_weather(self):
  p={"current":{"temperature_2m":28},"daily":{"time":["2026-12-25"],"temperature_2m_max":[31],"temperature_2m_min":[18]}}
  self.assertEqual(weather_summary(p)["warmest"]["max"],31)
 def test_github(self):
  s=github_summary({"login":"tirthxoxo","followers":1,"public_repos":2},[{"name":"a","language":"Python","stargazers_count":3}])
  self.assertEqual(s["total_stars"],3)
 def test_key(self): self.assertEqual(cache_key("city"," Gandhinagar "),"city:gandhinagar")
if __name__=="__main__": unittest.main()
