import unittest
from weather_bayes import predict_weather


class TestWeatherBayes(unittest.TestCase):
    def test_posteriors(self):
        p_rain, p_not_rain = predict_weather()
        self.assertAlmostEqual(p_rain, 0.7)
        self.assertAlmostEqual(p_not_rain, 0.3)


if __name__ == '__main__':
    unittest.main()
