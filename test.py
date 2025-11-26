from fastapi import FastAPI, HTTPException, Request, UploadFile, File
from pydantic import BaseModel
import sqlite3
import os
from datetime import datetime
import uvicorn
import csv
import io

app = FastAPI(title="Base Dourms Management API (SQLite)", version="1.0.0")

def row_to_dict(row):
    return {}


    
    



def csv_to_dict(csv_content: bytes) -> dict:
    
    try:
        # Read CSV content
        csv_text = csv_content.decode('utf-8')
        csv_reader = csv.DictReader(io.StringIO(csv_text))
        
        for row in csv_reader:
            soder_nomber = row.get('soder_nomber', '').strip()
            if not soder_nomber:  
                continue
            first_name = row.get('first_name', '').strip()
            if not first_name: 
                continue
            last_name = row.get('last_name', '').strip()
            if not last_name: 
                continue
            gender = row.get('gender', '').strip()
            if not gender:  
                continue
            city = row.get('city', '').strip()
            if not city:  
                continue
            distance = row.get('distance', '').strip()
            if not distance:  
                continue
        for row in csv_reader:

            

    except Exception as e:
        
        raise HTTPException(status_code=400, detail=f"Error importing CSV: {str(e)}")
    




@app.post("/management/upload-csv")
async def upload_csv(file: UploadFile = File(...)):
    """Upload a CSV file and append all rows to the todos table. Only appends to todos - CSV file is not stored."""
    # Validate file type
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="File must be a CSV file")
    
    # Read file content
    contents = await file.read()
   
    
    
    result = csv_to_dict(contents)
    
    return result    


if __name__ == "__test__":
    uvicorn.run(app, host="0.0.0.0", port=8001)