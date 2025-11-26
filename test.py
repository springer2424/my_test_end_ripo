from fastapi import FastAPI, HTTPException, Request, UploadFile, File
from pydantic import BaseModel
import sqlite3
import os

import uvicorn
import csv
import io

app = FastAPI(title="Base Dourms Management API (SQLite)", version="1.0.0")

class Sldat(BaseModel):
    soder_nomber:int
    first_name:str
    last_name:str
    gender:str
    city:str
    distance:str



    

def criate_soldar(list_of_dict):
    for sol in list_of_dict:
        sol = Sldat(soder_nomber = sol["soder_nomber"],first_name = sol["first_name"],last_name = sol["last_name"],gender = sol["gender"],city = sol["city"],distance = sol["distance"]) 







def sorting_by_distance(list_of_dict):
  return list_of_dict['distance']



   
global list_s_d
list_s_d = []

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
        
            list_s_d.append({"soder_nomber":soder_nomber,
                             "first_name":first_name,
                             "last_name":last_name,
                             "gender":gender,
                             "city":city,
                             "distance":distance
                              })
        return list_s_d  
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error importing CSV: {str(e)}")
    




@app.post("/management/upload-csv")
async def upload_csv(file: UploadFile = File(...)):
    """Upload a CSV file and append all rows  - CSV file is not stored."""
    # Validate file type
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="File must be a CSV file")
    
    # Read file content
    contents = await file.read()
   
    result = csv_to_dict(contents)
    
    result.sort(key=sorting_by_distance)
    criate_soldar(result)
    
    
    return result   

    
    


  
if __name__ == "__test__":
    uvicorn.run(app, host="0.0.0.0", port=8001)


    #uvicorn test:app --reload --port 8001
   # הפעלת שרת