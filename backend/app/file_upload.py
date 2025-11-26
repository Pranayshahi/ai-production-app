from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from pathlib import Path
import aiofiles
import uuid
from .auth import get_current_user
from .config import settings
from .rag import add_doc
Path(settings.UPLOAD_DIR).mkdir(parents=True, exist_ok=True)
router = APIRouter(prefix="/files", tags=["files"])
async def extract_text_from_pdf(path: Path):
    loop = __import__('asyncio').get_event_loop()
    import pdfminer.high_level
    return await loop.run_in_executor(None, lambda: pdfminer.high_level.extract_text(str(path)))
def extract_text_from_docx(path: Path):
    import docx
    doc = docx.Document(str(path))
    return "\n".join(p.text for p in doc.paragraphs)
@router.post("/upload")
async def upload_file(file: UploadFile = File(...), current_user=Depends(get_current_user)):
    filename = f"{uuid.uuid4()}_{file.filename}"
    out_path = Path(settings.UPLOAD_DIR) / filename
    async with aiofiles.open(out_path, "wb") as out_file:
        content = await file.read()
        await out_file.write(content)
    text = ""
    if file.filename.lower().endswith(".pdf"):
        text = await extract_text_from_pdf(out_path)
    elif file.filename.lower().endswith(".docx"):
        text = extract_text_from_docx(out_path)
    else:
        try:
            text = content.decode("utf-8", errors="ignore")
        except Exception:
            text = ""
    add_doc(str(filename), text)
    return {"filename": filename, "length": len(text)}
