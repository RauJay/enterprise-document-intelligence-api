from document_parser import parse_document, validate_document_fields
from fastapi import Depends, FastAPI
from api.models.health_models import HealthResponse
from api.models.document_models import DocumentParseRequest, DocumentParseResponse
from logger import FileLogger, Logger

app = FastAPI()

def get_logger() -> Logger:
    return FileLogger("Warning.log")

@app.get("/health")
def health():
    return HealthResponse(status="ok")

@app.post("/documents/parse")
def document_praser(input: DocumentParseRequest,
                    logger:  Logger = Depends(get_logger)) -> DocumentParseResponse:
    parsed_result = parse_document(input.document_text.strip().split("\n"), input.filename or "unnamed", logger)
    result = validate_document_fields(parsed_result)
    return DocumentParseResponse(filename=input.filename or "unnamed",
                                 extracted_fields=parsed_result,
                                 is_complete="complete" in result.lower(),
                                 completeness_message=result)