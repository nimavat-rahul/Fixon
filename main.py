from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import mysql.connector

app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="fixon_db"
)

cursor = db.cursor()

class Register(BaseModel):
    fullname:str
    email:str
    phone:str
    password:str
    role:str

class Login(BaseModel):
    email:str
    password:str

@app.post("/register")
async def register(user: Register):

    sql = """
    INSERT INTO users(fullname,email,phone,password,role)
    VALUES (%s,%s,%s,%s,%s)
    """

    values = (
        user.fullname,
        user.email,
        user.phone,
        user.password,
        user.role
    )

    cursor.execute(sql, values)
    db.commit()

    return {"message": "Registration Successful"}

@app.post("/login")
async def login(user:Login):
        
        cursor = db.cursor(dictionary=True)

        sql = "SELECT * from users where email=%s AND password =%s"

        values = (
            user.email,
            user.password
        )

        cursor.execute(sql,values)

        result = cursor.fetchone()

        if result:
            return {
                "message":"Login Successfull!",
                "success":True,
                "user":{
                    "id":result["id"],
                    "fullName":result["fullName"],
                    "email":result["email"],
                    "phone":result["phone"],
                    "role":result["role"]
                }
            }

        return {
            "message":"Invalid Email And Password!",
            "success":False}


    























# @app.get("/workers")
# async def get_workers():

#     cursor.execute("SELECT * FROM categories")
#     data = cursor.fetchall()

#     workers = []

#     for row in data:
#         workers.append({
#             "id": row[0],
#             "name": row[1],
#             "category": row[2],
#             "city": row[3],
#             "experience": row[4],
#             "rating": row[5],
#             "photo": row[6]
#         })

#     return workers

    
