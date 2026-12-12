# Enterprise Document Intelligence API

A small Python application that reads access-request documents from `documents/`,
parses their fields, and reports missing information. Warnings are written to
`warnings.log`.

## Requirements

- Git
- Python 3.12 or newer

The application and tests use only the Python standard library; no dependency
installation is needed.

## Clone and set up

```shell
git clone https://github.com/RauJay/enterprise-document-intelligence-api.git
cd enterprise-document-intelligence-api
```

Create and activate a virtual environment.

**Windows (PowerShell):**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```shell
python3.12 -m venv .venv
source .venv/bin/activate
```

## Run the application

Run this from the repository root so the application can find `documents/`:

```shell
python main.py
```

The program prints parsed documents and validation results. It appends warnings
to `warnings.log`.

## Run the tests

From the repository root, run:

```shell
python -m unittest discover -s tests -p "test*.py" -v
```

## Run Api tests

```shell
python -m unittest tests.api.test_api -v
```

## Run the API locally

From the repository root, activate the virtual environment and install dependencies:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn api.api:app --reload
```

## Sample API request and response

Send a `POST` request to:

```text
http://127.0.0.1:8000/documents/parse

Request Json:
{
  "filename": "access-request.txt",
  "document_text": "Requester: Jane Doe\nDepartment: Finance\nResource: ERP\nAccess: Read\nDuration: 30 days\nBusiness Justification: Monthly reporting"
}

Response Json:
{
  "filename": "access-request.txt",
  "extracted_fields": {
    "requester": "Jane Doe",
    "department": "Finance",
    "resource": "ERP",
    "access": "Read",
    "duration": "30 days",
    "business justification": "Monthly reporting"
  },
  "is_complete": true,
  "completeness_message": "Document is complete"
}