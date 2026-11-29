from unittest.mock import Mock
from logger import Logger


class TestDataFactory:
    @staticmethod
    def document_lines(removal_list=[],**overrides) -> list[str]:
        fields = {
            "requester": "Alex",
            "department": "Engineering",
            "resource": "Production database",
            "access": "Read",
            "duration": "30 days",
            "business justification": "Release support",
        }
        fields.update(overrides)

        for key in removal_list or []:
            fields.pop(key, None)

        return [
            f"{key} : {value}"
            for key, value in fields.items()
        ]

    @staticmethod
    def document_fields(removal_list=[], **overrides) -> dict[str, str]:
        fields = {
            "requester": "Alex",
            "department": "Engineering",
            "resource": "Production database",
            "access": "Read",
            "duration": "30 days",
            "business justification": "Release support",
        }

        fields.update(overrides)

        for key in removal_list or []:
            fields.pop(key, None)

        return fields

    @staticmethod
    def validation_message(key, missing_lst=[]) -> str:
        messages = {
             "comp": "Document is complete",
             "msng_flds": f"Fields {", ".join(missing_lst)} are missing",
             "msng_dtls": f"Field details for {", ".join(missing_lst)} are missing"   
        }

        return messages[key]


    @staticmethod
    def logger() -> Mock:
        return Mock(spec=Logger)

    