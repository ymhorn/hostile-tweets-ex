from manager import InfoBuilder
from fastapi import FastAPI


app = FastAPI()

info = InfoBuilder()

info.build('mongodb+srv://IRGC:iraniraniran@iranmaldb.gurutam.mongodb.net/',
        'IranMalDB','tweets','_id','Text',
         '..\data\weapon_list.txt')

@app.get('/')
async def get_info():
    return info.json

