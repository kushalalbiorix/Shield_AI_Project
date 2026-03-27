
import pandas as pd
import joblib

class Prediction():
    def __init__(self):
        self.model = joblib.load('models/maintenance_model.pkl')        
        
    def get_predication(
        self,
        timestamps:str= '2024-05-20 14:30:00',
        temperature:float =95,
        vibration:float = 3.8,
        pressur:int = 98
    ):
        new_row = pd.DataFrame(
            {
                'timestamps': [timestamps],
                'temperature': [temperature],
                'vibration': [vibration],
                'pressur': [pressur]
            }
        )
        result = self.predict_failure(new_row)
        print(f"Prediction for new data: {'FAILURE' if result[0] == 1 else 'HEALTHY'}")
        return result
        
    
    def predict_failure(self,new_data:pd.DataFrame):
        new_data["timestamps"] = pd.to_datetime(new_data["timestamps"])
        hour = new_data["timestamps"].dt.hour
        new_data['hour'] = hour
        features = new_data[['temperature', 'vibration', 'pressur', 'hour']]
   
        predictions = self.model.predict(features)
    
        return predictions

if __name__ == "__main__":
    model = Prediction()
    response = model.get_predication(timestamps = '2024-05-20 14:30:00' , temperature = 44, vibration = 4,pressur = 98)
    print(response)
