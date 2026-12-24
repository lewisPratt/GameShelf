from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import unittest


class NewVisitorTest(unittest.TestCase):

    def setUp(self):
        self.browser = webdriver.Firefox()

    def tearDown(self):
        self.browser.quit()
       

    def test_can_see_home_page(self):
        #new visitor comes to the site and opens the home page
        self.browser.get('http://localhost:8000')
        #visitor can see the title of the page in the tab.
        time.sleep(2)
        self.assertIn("Game Shelf - Keep track of your collection",self.browser.title, f"title is {self.browser.title}")

        #visitor can see a header element with the app name 
        header_text = self.browser.find_element(By.ID, 'index-header').text
        self.assertIn("Game Shelf",header_text, "no top level header found}")

        #visitor can see links to game add page, browse page and /login page. 
        nav_content = self.browser.find_element(By.ID,"navigation-container").text
        self.assertIn("Activity",nav_content)
        
        #visitor can see a paragraph that explains the sites purpose and how to use.
        self.assertTrue(self.browser.find_element(By.ID,"welcome-paragraph"))

        #visitor can see a list of recently added games that other people have added to their collections. 

        self.fail('all current tests completed')


class browseActivityTest(unittest.TestCase):

    def setUp(self):
        self.browser = webdriver.Firefox()

    def tearDown(self):
        self.browser.quit()

    def test_can_browse_activity(self):

        #visitor visits the home page
        self.browser.get("http://localhost:8000")

        #nav elements are visible to the visitor
        self.assertTrue(self.browser.find_element(By.ID,"navigation-container"))

        #activity page link is visible to the visitor
        nav_content = self.browser.find_element(By.ID,"navigation-container").text
        self.assertIn("Activity",nav_content)

        #visitor clicks link on home page to visit browse activity page
        
        #Visitor can see the tab title that shows the purpose of the page

        #visitor can see the top level heading that identifies the page

        #visitor can see a paragraph describing the purpose of the browse page

        #Visitor can see a list of activity items that have been added by other users. 

        #visitor can click on activity item to see more information about it
        self.fail("all current tests complete and clear")

if __name__ == "__main__":
    unittest.main()