import os
from dotenv import load_dotenv

from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

load_dotenv()

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
SPREADSHEET_ID = os.getenv("SPREADSHEET_ID")


def get_service():
    creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    if creds.expired and creds.refresh_token:
        creds.refresh(Request())

    service = build("sheets", "v4", credentials=creds)
    return service


def insert_row(name, age, gender, city):
    service = get_service()

    body = {
        "values": [[name, age, gender, city]]
    }

    service.spreadsheets().values().append(
        spreadsheetId=SPREADSHEET_ID,
        range="Sheet1!A:D",
        valueInputOption="RAW",
        body=body
    ).execute()

    return "Record inserted successfully."


def read_rows():
    service = get_service()

    result = service.spreadsheets().values().get(
        spreadsheetId=SPREADSHEET_ID,
        range="Sheet1!A:D"
    ).execute()

    values = result.get("values", [])

    if not values:
        return "No records found."

    output = []

    for i, row in enumerate(values, start=1):
        output.append(f"{i}. {row}")

    return "\n".join(output)


def update_row(row_number, name, age, gender, city):
    service = get_service()

    body = {
        "values": [[name, age, gender, city]]
    }

    service.spreadsheets().values().update(
        spreadsheetId=SPREADSHEET_ID,
        range=f"Sheet1!A{row_number}:D{row_number}",
        valueInputOption="RAW",
        body=body
    ).execute()

    return "Record updated successfully."


def delete_row(row_number):
    service = get_service()

    spreadsheet = service.spreadsheets().get(
        spreadsheetId=SPREADSHEET_ID
    ).execute()

    sheet_id = spreadsheet["sheets"][0]["properties"]["sheetId"]

    request = {
        "requests": [
            {
                "deleteDimension": {
                    "range": {
                        "sheetId": sheet_id,
                        "dimension": "ROWS",
                        "startIndex": row_number - 1,
                        "endIndex": row_number
                    }
                }
            }
        ]
    }

    service.spreadsheets().batchUpdate(
        spreadsheetId=SPREADSHEET_ID,
        body=request
    ).execute()

    return "Record deleted successfully."