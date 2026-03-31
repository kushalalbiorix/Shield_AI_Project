import json
import time
import numpy as np
from typing import Dict,List
from datetime import datetime
import logging
from kafka_config.kafka_producer import KafkaDataProducer

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class MachineDataSimulator:
    
    
    def __init__(self,machine_id:str):
        self.machine_id = machine_id
        self.time_step = 0
        
        # Base parameters for different sensors
        self.base_temp = 75.0  # Celsius
        self.base_vibration = 1.5  # mm/s
        self.base_pressure = 100.0  # PSI
        self.base_rpm = 1500.0  # RPM
        
        # Trend parameters
        self.temp_trend = 0.0
        self.degradation_factor = 0.0
        self.cycle_phase = 0.0
        
    def generate_sensor_reading(self) -> Dict:
        """Generate a single sensor reading with realistic patterns"""
        
        self.time_step += 1
        self.cycle_phase = (self.time_step * 0.1) % (2 * np.pi)
        
        # Simulate gradual degradation over time
        self.degradation_factor = min(self.time_step * 0.0001, 0.3)
        
        
        # Temperature: Gradual upward trend with daily cycles
        temp_cycle = 5 * np.sin(self.cycle_phase)
        temp_noise = np.random.normal(0, 1.5)
        temp_drift = self.degradation_factor * 20  # Gradual heating
        temperature = self.base_temp + temp_cycle + temp_noise + temp_drift
        
        # Vibration: Increases with degradation
        vib_cycle = 0.1 * np.sin(self.cycle_phase * 2)
        vib_noise = np.random.normal(0, 0.5)
        vib_increase = self.degradation_factor * 1.5
        vibration = self.base_vibration + vib_cycle + vib_noise + vib_increase

        # Pressure: Small fluctuations with occasional spikes
        pressure_noise = np.random.normal(0, 2)
        pressure_spike = 10 if np.random.random() < 0.05 else 0
        pressure = self.base_pressure + pressure_noise + pressure_spike
        
        
        # RPM: Correlated with temperature
        rpm_variation = 50 * np.sin(self.cycle_phase)
        rpm_noise = np.random.normal(0, 10)
        rpm = self.base_rpm + rpm_variation + rpm_noise
        
        # Operating hours increment
        operating_hours = self.time_step * 0.016667  # ~1 minute per reading
        
        # Detect potential failure conditions
        failure_risk = self._calculate_failure_risk(temperature, vibration)
        
        return {
            "machine_id": self.machine_id,
            "timestamp": datetime.utcnow().isoformat(),
            "sensors": {
                "temperature": round(temperature, 2),
                "vibration": round(vibration, 3),
                "pressure": round(pressure, 2),
                "rpm": round(rpm, 1)
            },
            "metadata": {
                "operating_hours": round(operating_hours, 2),
                "time_step": self.time_step,
                "failure_risk": failure_risk
            }
        }
        
    def _calculate_failure_risk(self, temp: float, vibration: float) -> str:
        """Calculate failure risk based on sensor thresholds"""
        
        if temp > 100 or vibration > 1.5:
            return "HIGH"
        elif temp > 90 or vibration > 1.0:
            return "MEDIUM"
        else:
            return "LOW"
        
    
    
def main():
    
    MACHINE_ID = 'MACHINE_004'
    INTERVAL_SECONDS = 2
    KAFKA_BROKER = ['localhost:9092']
    SENSOR_TOPIC = 'machine_sensors'
    ALERT_TOPIC = 'failure_alerts'
    
    simulator = MachineDataSimulator(MACHINE_ID) #Testing data genration script 
    producer = KafkaDataProducer(KAFKA_BROKER)
    try:
        reading_count = 0
        while True:
            # Generate sensor reading
            sensor_data = simulator.generate_sensor_reading()
            print(sensor_data)
            producer.send_sensor_data(SENSOR_TOPIC, sensor_data)
            
            reading_count += 1
            if sensor_data['metadata']['failure_risk'] == 'HIGH':
                alert = {
                    "alert_type": "HIGH_RISK_DETECTED",
                    "machine_id": MACHINE_ID,
                    "timestamp": sensor_data['timestamp'],
                    "sensors": sensor_data['sensors'],
                    "message": "Critical sensor values detected - immediate inspection required"
                }
                print("Failure risk :",alert)
                
                producer.send_failure_alert(ALERT_TOPIC, alert)
            
            # Progress update every 10 readings
            if reading_count % 10 == 0:
                logger.info(f"📊 Total readings sent: {reading_count}")
            
            # Wait before next reading
            time.sleep(INTERVAL_SECONDS)
            
    except KeyboardInterrupt:
        logger.info("\n⏹️  Shutting down producer...")
    except Exception as e:
        logger.error(f"❌ Unexpected error: {e}")
    finally:
        
        logger.info("👋 Producer stopped")
        

if __name__ == "__main__":
    main()