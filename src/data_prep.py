import numpy as np
import pandas as pd
from src.data_format import DataFormat

MAX_TEMPERATURE = 85
MAX_VIBRATION = 4

class DataGenration(DataFormat):
    
    def __init__(self,number_of_year = 1,start_time = "2025-01-01 00:00:00"):
        self.total_rows = (number_of_year*365) * 24 * 2
        self.data = pd.DataFrame()
        self.start_time = start_time
        self.max_temp = MAX_TEMPERATURE
        self.max_vibration = MAX_VIBRATION
        
    def genrate_data(self):
        
        self.data["machine_id"] = self._get_machine_id()
        self.data["timestamps"] = self._get_timestamps()
        self.data["temperature"] = self._get_temperature(max_temp=self.max_temp)
        self.data["vibration"] = self._get_vibration(max_vibration=self.max_vibration)
        self.data["pressur"] = self._get_pressur()
        self.data["failure_label"] = self._get_failure_label(max_temp=self.max_temp,max_vibration=self.max_vibration)
        self.dowload_data()
        return self.data
        
    
    def _get_timestamps(self):
        return pd.date_range(start = self.start_time,periods=self.total_rows,freq = "30min")
        
    def _get_temperature(self,max_temp=85):
        
        if max_temp > 100:
            raise ValueError(f"max_temperature limit is between 0 to 100. Please set value between 1 to 100 ")
        
        number_of_failer= int(self.total_rows * 0.40)
        number_of_nonfailer = self.total_rows - number_of_failer
        high_temp = np.random.randint(max_temp,110,size = number_of_failer)
        lower_temp = np.random.randint(0,max_temp,size = number_of_nonfailer)
        temperature = np.concatenate([lower_temp, high_temp])
        np.random.shuffle(temperature)
        return temperature
    
    def _get_vibration(self,max_vibration=4):
        
        if max_vibration > 5:
            raise ValueError(f"max_vibration limit is between 0 to 5. Please set value between 1 to 5 ")
        
        number_of_failer= int(self.total_rows * 0.40)
        number_of_nonfailer = self.total_rows - number_of_failer
        high_vib = np.random.uniform(0,max_vibration,size = number_of_nonfailer)
        lower_vib = np.random.uniform(max_vibration,5,size = number_of_failer)
        vibration = np.concatenate([high_vib,lower_vib])
        np.random.shuffle(vibration)
        return vibration
    
    def _get_pressur(self):
        
        return np.random.uniform(0,100,size = self.total_rows)
    
    def _get_failure_label(self,max_temp=85,max_vibration = 4):
        
        failure_label = np.where((self.data["temperature"] >max_temp ) & (self.data["vibration"] > max_vibration),1,0)
        return failure_label
        
    def _get_machine_id(self):
        return np.random.randint(1,10,self.total_rows)
    

    def dowload_data(self):
        self.data.to_csv("data/updated_matchine_data.csv",index = False)
        

if __name__ == "__main__":
    data_genrate = DataGenration()
    data = data_genrate.genrate_data()
    print(data)
    
    