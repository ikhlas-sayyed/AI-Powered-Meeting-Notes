from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
from app.transcribe import transcribe_audio
from app.summarize import summarize_text
from app.database import save_meeting, search_meetings

app = FastAPI()

@app.post("/upload/")
async def upload_meeting(file: UploadFile = File(...)):
    file_path = f"temp_{file.filename}"
    with open(file_path, "wb") as f:
        f.write(await file.read())

    transcript = transcribe_audio(file_path)
    summary, action_items = summarize_text(transcript)
    meeting_id = save_meeting(file.filename, transcript, summary, action_items)
    
    return JSONResponse({
        "meeting_id": meeting_id,
        "transcript": transcript,
        "summary": summary,
        "action_items": action_items
    })

@app.get("/search/")
def search(query: str):
    results = search_meetings(query)
    return {"results": results}
