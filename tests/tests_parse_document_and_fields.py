import unittest
import tempfile
from pathlib import Path

from document_parser import parse_document, validate_document_fields, REQUIRED_FIELDS, get_contents_for_files
from factory_data.test_data_factory import TestDataFactory

class PraseDocumentTests(unittest.TestCase):
    def test_parses_documents_fields(self):
        lines = TestDataFactory.document_lines(
            requester="Jane Doe",
            access = "Read only"
        )

        logger = TestDataFactory.logger()
        document = parse_document(lines, "access.txt", logger)

        self.assertEqual(document["requester"], "Jane Doe")
        self.assertEqual(document["access"], "Read only")

        logger.warning.assert_not_called()

    def test_reports_documents_fields(self):
        lines = TestDataFactory.document_lines(
            Requester="Jane Doe",
            access = "Read only"
        )

        logger = TestDataFactory.logger()

        document = parse_document(lines, "access.txt", logger)

        self.assertNotEqual(document["requester"], "Jane Doe")

        logger.warning.assert_called_once_with("access.txt", line_number=7, duplicate=True)

    def test_reports_documents_malformed_lines(self):
        logger = TestDataFactory.logger()
        document = parse_document(["Malformed lines"], "access.txt", logger)

        logger.warning.assert_called_once_with(document_filename="access.txt", line_number=1)

    def test_returns_complete_document_message(self):
        parsed_document = TestDataFactory.document_fields()

        result = validate_document_fields(parsed_document)

        self.assertEqual(result, TestDataFactory.validation_message("comp"))
        

    def test_returns_fields_missing_message(self):
        missing = ["requester"]
        parsed_document = TestDataFactory.document_fields(missing)

        result = validate_document_fields(parsed_document)

        self.assertEqual(result, TestDataFactory.validation_message("msng_flds", missing))


    def test_returns_missing_details_message(self):
        missing = ["requester"]
        parsed_document = TestDataFactory.document_fields(requester="")

        result = validate_document_fields(parsed_document)

        self.assertEqual(result, TestDataFactory.validation_message("msng_dtls", missing))

    def test_double_colon_in_field_should_work(self):

        logger = TestDataFactory.logger()
        parsed_document = TestDataFactory.document_lines(**{
        "duration": "02:30 hrs",
        "business justification": "requires access to system:component",
        })

        parsed_result = parse_document(parsed_document,"access.txt", logger)
        result = validate_document_fields(parsed_result)

        self.assertEqual(parsed_result["business justification"], "requires access to system:component")
        self.assertEqual(result, TestDataFactory.validation_message("comp"))

    def test_parsing_two_documents_with_same_fields_dont_mix(self):
        logger = TestDataFactory.logger()
        lines1 = TestDataFactory.document_lines(["resource","access","duration", "business justification"],
            requester="Jane Doe",
            access = "Read only"
        )
        parsed_doc1 = parse_document(lines1, "access.txt", logger)

        lines2 = TestDataFactory.document_lines(
            requester="John Doe",
            access = "Read Write"
        )

        
        parsed_doc2 = parse_document(lines2, "access.txt", logger)

        self.assertNotEqual(parsed_doc1["requester"], parsed_doc2["requester"])
        self.assertNotIn("resource", parsed_doc1)
        self.assertIn("resource", parsed_doc2)

    def test_checks_empty_file_runs(self):
        logger = TestDataFactory.logger()
        with tempfile.TemporaryDirectory() as tmp_dir:
            key = "access.txt"
            empty_file = Path(tmp_dir) / key
            empty_file.write_text("", encoding="utf-8")
            parsed_doc = get_contents_for_files(Path(tmp_dir))
            parsed_result = parse_document(parsed_doc[key].split("\n"), key, logger)
            result = validate_document_fields(parsed_result)   

            self.assertEqual(parsed_doc, {key:""})
            self.assertEqual(result, TestDataFactory.validation_message("msng_flds", REQUIRED_FIELDS))
        

if __name__ == "__main__":
    unittest.main() 
   