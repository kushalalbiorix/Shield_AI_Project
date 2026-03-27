from abc import ABC, abstractmethod


class DataFormat(ABC):
    
    @abstractmethod
    def _get_timestamps(self):
        pass
    
    @abstractmethod
    def _get_temperature(self):
        pass
    
    @abstractmethod
    def _get_vibration(self):
        pass
    
    @abstractmethod
    def _get_pressur(self):
        pass
    
    @abstractmethod
    def _get_failure_label(self):
        pass
    
    @abstractmethod
    def _get_machine_id(self):
        pass
    
    