import shutil
import tempfile
from fastapi import APIRouter, UploadFile, Depends
from app.api.deps import get_api_key, common_deps
from app.workers.ingest_tasks import ingest_task

router = APIRouter()

@router.post("/ingest")
def ingest_endpoint(
    source_type: str,
    file: UploadFile | None = None,
    url: str | None = None,
    api_key: str = Depends(get_api_key),
    _=Depends(common_deps),
):
    if source_type in ("pdf", "txt"):
        tmp = tempfile.NamedTemporaryFile(delete=False)
        shutil.copyfileobj(file.file, tmp)
        tmp.close()
        ingest_task(source_type, tmp.name, api_key)
    else:
        ingest_task("web", url, api_key)

    return {"status": "queued"}
