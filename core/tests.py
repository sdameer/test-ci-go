from rest_framework.test import APITestCase
from rest_framework import status


class HelloAPITest(APITestCase):

    def test_hello_api(self):
        response = self.client.get("/api/hello")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["message"], "working ...")
        
class HaiAPITest(APITestCase):
    
    def test_hai_api(self):
        res = self.client.get("/api/hi")

        self.assertEqual(res.status_code , status.HTTP_200_OK)