from fastapi import FastAPI
from ml_engine.model import ShieldModelv2
from pydantic import BaseModel, Field



app = FastAPI()


class PredictSchema(BaseModel):
    
    
    
    temperature:float = Field(..., description="current Temperature in C.", example= 44)
    vibration:float = Field(..., description="current vibration ", example= 3)
    pressur:float = Field(..., description="pressue ", example= 98)
    operating_hours:float = Field(...,description="matchine runing hourse",example=2)
    rpm:float = Field(...,description="current rpm",example= 1400)


@app.post("/predict")
def prdict(request:PredictSchema):
    
    new_data = {
        "operating_hours": request.operating_hours,
        "temperature": request.temperature,
        "rpm": request.rpm,
        "vibration":request.vibration,
        "pressure": request.pressur
    }
    
    model = ShieldModelv2()
    response= model.prdict(new_data)
    print("Respose : ",response)

    return {"failure_risk":response}