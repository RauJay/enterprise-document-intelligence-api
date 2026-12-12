import unittest

from fastapi.testclient import TestClient
from api.api import app

class ApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)


    def test_health_endpoint(self):
        response = self.client.get("/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_document_parser_returns_unprocesseable_for_empty_json(self):
        response = self.client.post("/documents/parse", json={})

        self.assertEqual(response.status_code, 422)

        detail = response.json()["detail"]
        self.assertEqual(detail[0]["loc"], ["body", "document_text"])
        self.assertEqual(detail[0]["msg"], "Field required")
        self.assertEqual(detail[0]["type"], "missing")

    def test_document_parser_returns_incompleteness_for_incomplete_document(self):
        response = self.client.post("/documents/parse",
                                      json={
                                            "filename": "incomplete.txt",
                                            "document_text": "Requester: Jane Doe"
                                            })


        self.assertEqual(response.status_code, 200)
        self.assertEqual(False, response.json()["is_complete"])
        self.assertEqual("Fields department, resource, access, duration, business justification are missing", response.json()["completeness_message"])

    def test_document_parser_returns_completeness_for_complete_document(self):
            response = self.client.post("/documents/parse",
                                         json={
                            "filename": "complete.txt",
                            "document_text": (
                                "Requester: Jane Doe\n"
                                "Department: Finance\n"
                                "Resource: ERP\n"
                                "Access: Read\n"
                                "Duration: 30 days\n"
                                "Business Justification: Monthly reporting"
                            ),
            },)
    
    
            self.assertEqual(response.status_code, 200)
            self.assertEqual(True, response.json()["is_complete"])
            self.assertEqual("Document is complete", response.json()["completeness_message"])

if __name__ == "__main__":
    unittest.main()