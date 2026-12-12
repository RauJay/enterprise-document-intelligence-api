# Week 1
Bug in test test_double_colon_in_field_should_work
Logic tested never processed through actual line processing function
parse_documents.

Diagnosis: Indentified during review.
Fix: Refactored the test to now pass through core processing logic.

# Week 2
**Day 8**
ASGI
It's a contract implemented by uvicron server in current project which adds support for Non blocking request processing capability to the server.
server
hosts a socket or a listener on the machine it's being setup
python -m uvicorn api.api:app --reload command used to invoke a server which now lets FASTAPI handle the request further
FastAPI
creates a routing object to route inbound requests to an endpoint

**Day 9**
why a structurally valid request can still contain an incomplete document?
Pydantic model validation ensures data is of expcted shape and type it doesn't
enforce constraint on document_text missing fields this would be business responsbility hence the response model depicts these details

**Day 11**
Explain why HTTP 4xx and 5xx have different meanings.
4xx generally denotes that the user is not interacting with end point properly i.e not a legible user etc
5xx denotes our systems were incapble to process the request.

**Day 12**
Direct function test is used to test core buiness logic.
API tests to validate API behaves as expeceted without needing a server.

**Day 14**
Diagnosed: Code review
Filelogger use load creating a file handler with OS which is crtical resource which was fixed using Depedency injecting it using Depends of FastAPI

Request is made by the client with necessary details which is first
validated by Pydantic model validators after which FastAPI's end points
process the request using parser which is the core component