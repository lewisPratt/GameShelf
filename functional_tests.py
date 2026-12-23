from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import unittest


class NewVisitorTest(unittest.TestCase):

    def setUp(self):
        self.browser = webdriver.Firefox()

    def tearDown(self):
       # self.browser.quit()
       pass

    def test_can_see_home_page(self):
        #new visitor comes to the site and opens the home page
        self.browser.get('http://localhost:8000')
        #visitor can see the title of the page in the tab, as well as a clear header text
        self.assertIn("Game Shelf - Keep track of your collection",self.browser.title, f"title is {self.browser.title}")
        #visitor can see links to game add page, browse page and /login page. 

        #visitor can see a paragraph that explains the sites purpose and how to use.

        #visitor can see a list of recently added games that other people have added to their collections. 

        self.fail('all current tests completed')
        
if __name__ == "__main__":
    unittest.main()