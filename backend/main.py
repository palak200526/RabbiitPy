from fastapi import FastAPI, UploadFile, File, Form
import pandas as pd
from email_service import send_email
from ai_service import generate_summary
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Sales Insight Automator")


@app.get("/")
def home():
    return {"message": "Backend running"}


@app.post("/upload")
async def upload_file(file: UploadFile = File(...), email: str = Form(...)):

    # Read file
    if file.filename.endswith(".csv"):
        df = pd.read_csv(file.file)

    elif file.filename.endswith(".xlsx"):
        df = pd.read_excel(file.file)

    else:
        return {"error": "Invalid file format"}

    # Convert dataframe to text for AI
    data = df.to_string()

    # Generate AI summary
    summary = generate_summary(data)

    # Send email safely
    try:
        send_email(email, summary)
    except Exception as e:
        print("Email error:", e)

    return {
        "summary": summary,
        "send_to": email
    }