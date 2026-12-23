import unittest
from streamlit.testing.v1 import AppTest
class UITests(unittest.TestCase):
    def test_valid_and_invalid_input(self):
        app=AppTest.from_file('app.py',default_timeout=30).run()
        self.assertFalse(app.exception)
        app.button[0].click().run()
        self.assertFalse(app.exception)
        self.assertTrue(len(app.success)+len(app.warning)>0)
        self.assertTrue(len(app.dataframe)>0)
        app.text_area[0].set_value('{bad')
        app.button[0].click().run()
        self.assertFalse(app.exception)
        self.assertTrue(app.error)
