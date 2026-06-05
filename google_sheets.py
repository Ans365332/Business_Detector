import os
import gspread
from google.oauth2.service_account import Credentials
from config.config import SHEET_ID

# Google API scope
scope = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

# Get absolute path of credentials.json
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CREDS_PATH = os.path.join(BASE_DIR, "credentials.json")

# Authenticate Google service account
creds = Credentials.from_service_account_file(
    CREDS_PATH,
    scopes=scope
)

# Create client
client = gspread.authorize(creds)

# Open sheet
sheet = client.open_by_key(SHEET_ID).sheet1


# Save data function
def save_to_sheet(
    business_id,
    title,
    address,
    phone,
    website,
    rating,
    reviews,
    postcode,
    category
):
    sheet.append_row([
        business_id,
        title,
        address,
        phone,
        website,
        rating,
        reviews,
        postcode,
        category
    ])