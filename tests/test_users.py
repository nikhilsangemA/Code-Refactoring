import unittest
import json
from app import create_app

class UserTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app().test_client()

    def test_health_check(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)

    def test_create_user(self):
        response = self.app.post('/users', json={
            'name': 'John Doe',
            'email': 'john@example.com',
            'password': 'secret'
        })
        self.assertEqual(response.status_code, 201)
