import pandas as pd
import joblib


class ShieldModelv2():
    
    def __init__(self):
        
        self.model  = self._get_model()
        self.norm_parmas = self._get_norm_parmas()
        
        
    def _get_model(self):
        model = joblib.load("models/maintenance_model.pkl")
        return model
    
    def _get_norm_parmas(self):
        return joblib.load("models/norm_params.pkl")
    
    
    def prdict(self,new_data):
        input_data = pd.DataFrame([new_data])
        input_data["temp_norm"] = input_data["temperature"] / self.norm_parmas["temperature"]
        input_data["rpm_norm"] = input_data["rpm"] / self.norm_parmas["rpm"]
        input_data["vibration_norm"] = input_data["vibration"] / self.norm_parmas["vibration"]
        input_data["pressure_norm"] = input_data["pressure"] / self.norm_parmas["pressure"]

        # Feature order MUST match training
        X = input_data[['operating_hours', 'temp_norm', 'rpm_norm', 'vibration_norm', 'pressure_norm']]

        
        prediction = self.model.predict(X)
        
        response_format = {
            0:"LOW",
            1:"MEDIAM",
            2:"HIGH"
        }
                
        return response_format.get(prediction[0])


if __name__ == "__main__":
    
    new_data = {
        "operating_hours": 1200,
        "temperature": 65,
        "rpm": 1400,
        "vibration": 12.8,
        "pressure": 95
    }
    
    model = ShieldModelv2()
    response= model.prdict(new_data)
    print("Respose : ",response)