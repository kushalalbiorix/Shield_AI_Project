import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report, confusion_matrix
import joblib

class TrainModel():
    
    def __init__(self,file_path = "data/updated_matchine_data.csv"):
        self.data = pd.read_csv(file_path)
        self.data["hour"] = self._create_hour()
        self.features = self.data[['temperature', 'vibration', 'pressur', 'hour']]
        self.label = self.data['failure_label']
        self.model = DecisionTreeClassifier(random_state=42)
    
    def _create_hour(self):
        
        self.data["timestamps"] = pd.to_datetime(self.data["timestamps"])
        return  self.data["timestamps"].dt.hour
        
        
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
    
    model = TrainModel()
    model.start_training()
    

    
        
        