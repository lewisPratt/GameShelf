from django.test import TestCase
    

# Create your tests here.
class IndexViewTest(TestCase):
    def test_index_view(self):
        response = self.client.get('/game_manager/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'index.html')