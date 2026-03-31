""" 
    - v0.2  
        This version is for testing purposes only.  
        The model is trained using a RandomForestClassifier.  
        The dataset has been updated, as the model output now depends only on vibration data.
    - 
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
import matplotlib.pyplot as plt
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report, confusion_matrix
import joblib


TRANING_DATA = ["sensor_data_2771a007.csv","sensor_data_92a96864.csv","sensor_data_9e3dc51e.csv","sensor_data_c8ab0465.csv"]

class TraningModel():
    
    def __init__(self,files = TRANING_DATA ):
        
        self.data = self._get_data(files)
        self._update_dataset_vibration_config()
        self._label_one_hot_encode()
        self.normalize_params = self._normalization()
        self.features = self.data[['operating_hours', 'temp_norm', 'rpm_norm', 'vibration_norm', 'pressure_norm']]
        self.label = self.data['status_numeric']
        self.model:RandomForestClassifier = self._get_model()
    
    
    def _get_data(self,files):
        
        if not files:
            raise ValueError("Data Not Exist.")
        
        data = pd.concat(map(pd.read_csv,files),ignore_index=True)
        
        # drop data whree failure_risk is null , othere data process is pending 
        data.dropna(subset=["failure_risk"],inplace = True)
        
        return data

    def _get_model(self):
        model = RandomForestClassifier(
            n_estimators=200,
            max_depth=6,
            random_state=42
        )
        return model
        
    
    def _update_dataset_vibration_config(self):
        self.data.loc[
            (self.data["temperature"] > 80) &
            (self.data["rpm"] > 1500) &
            (self.data["pressure"] > 100),
            "failure_risk"
        ] = "HIGH"
       
    def _label_one_hot_encode(self):
        status_map = {
            'LOW': 0, 
            'MEDIUM': 1, 
            'HIGH': 2
        }
        self.data['status_numeric'] = self.data['failure_risk'].map(status_map)
    
    
    def _normalization(self):
        self.norm_params = {
            "temperature": self.data["temperature"].max(),
            "rpm": self.data["rpm"].max(),
            "status_numeric": self.data["status_numeric"].max(),
            "vibration": self.data["vibration"].max(),
            "pressure": self.data["pressure"].max(),
        }
        self.data["temp_norm"] = self.data["temperature"] / self.norm_params["temperature"]
        self.data["rpm_norm"] = self.data["rpm"] / self.norm_params["rpm"]
        self.data["status_norm"] = self.data["status_numeric"] / self.norm_params["status_numeric"]
        self.data["vibration_norm"] = self.data["vibration"] / self.norm_params["vibration"]
        self.data["pressure_norm"] = self.data["pressure"] / self.norm_params["pressure"]

        return self.norm_params


    def _split_data(self):
        feature_train, feature_test, label_train, label_test = train_test_split(self.features, self.label, test_size=0.2, random_state=42)
        return feature_train, feature_test, label_train, label_test

    def start_training(self):
    
        feature_train, feature_test, label_train, label_test = self._split_data()
        
        self.model.fit(feature_train,label_train)
        
        self._testing_model(feature_test,label_test)
        
        print("Thank you ! ")
        # Save
        joblib.dump(self.model, 'models/maintenance_model.pkl')
        joblib.dump(self.norm_params, "models/norm_params.pkl")
        # # Load later in a different script
        # loaded_model = joblib.load('maintenance_model.pkl')
        return self.model
    
    
    def _testing_model(self,feature_test,label_test):
        print("--"*50)
        print("Testing is started. Please Wait !")
        label_predict = self.model.predict(feature_test)
        accuracy = accuracy_score(label_test, label_predict)
        print(f'Accuracy Score: {accuracy}')
        print("confusion_matrix:")
        cm = confusion_matrix(label_test, label_predict)
        print(cm)
        print("classification_report:")
        print(classification_report(label_test, label_predict))
        print("Testing Is Done.")

if __name__=="__main__":
    
    model = TraningModel()
    model.start_training()