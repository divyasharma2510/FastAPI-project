from fastapi import FastAPI
from pydantic import BaseModel
from model import model
import uvicorn

app = FastAPI()
#app is the object of FastAPI class

class InputData(BaseModel):
    feature1: float # feature1 means no of inputs
    #Add more features if more no of input features are there if needed

@app.get('/')
def index():
    return {'message' : 'hello world'}

@app.post('/predict')
def predict(data: InputData):
    input_feature = [[data.feature1]]
    prediction = model.predict(input_feature)
    return {"Prediction": prediction[0]}