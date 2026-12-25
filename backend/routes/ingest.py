
from fastapi import APIRouter, UploadFile, File, HTTPException
from pathlib import Path

from services.json_processor import flatten_orders
from services.csv_processor import load_products
from services.xml_processor import load_shipments

router = APIRouter()

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


async def save_file(file, extension, filename):
    if not file.filename.lower().endswith(extension):
        raise HTTPException(
            status_code=400,
            detail=f"Please upload a {extension} file"
        )

    content = await file.read()

    if not content:
        raise HTTPException(400, "Uploaded file is empty")

    path = DATA_DIR / filename
    path.write_bytes(content)


@router.post("/ingest/json")
async def ingest_json(file: UploadFile = File(...)):
    try:
        await save_file(file, ".json", "Orders.json")
        df = flatten_orders()

        return {
            "message": "JSON processed successfully",
            "records": len(df)
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(400, str(e))


@router.post("/ingest/csv")
async def ingest_csv(file: UploadFile = File(...)):
    try:
        await save_file(file, ".csv", "Products.csv")
        df = load_products()

        return {
            "message": "CSV processed successfully",
            "records": len(df)
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(400, str(e))


@router.post("/ingest/xml")
async def ingest_xml(file: UploadFile = File(...)):
    try:
        await save_file(file, ".xml", "Shipment.xml")
        df = load_shipments()

        return {
            "message": "XML processed successfully",
            "records": len(df)
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(400, str(e))
