from pydantic import BaseModel

class DocumentParseRequest(BaseModel):
    document_text : str 
    filename: str | None = None


class DocumentParseResponse(BaseModel):
    filename: str | None = None
    extracted_fields : dict[str, str]
    is_complete: bool
    completeness_message: str