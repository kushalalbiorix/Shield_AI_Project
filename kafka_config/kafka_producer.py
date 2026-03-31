from typing import List, Dict
from kafka import KafkaProducer
import json
import logging
# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class KafkaDataProducer:
    
    
    def __init__(self,bootstrap_servers:List[str] = ['localhost:9092']):
        
        self.bootstrap_servers = bootstrap_servers
        self.producer = None
        self._connect()
        
        
    def _connect(self):
        
        try:
            self.producer = KafkaProducer(
                bootstrap_servers = self.bootstrap_servers,
                value_serializer=lambda v: json.dumps(v).encode('utf-8'),
                key_serializer=lambda k: k.encode('utf-8') if k else None,
                acks='all',
                retries=3,
                max_in_flight_requests_per_connection=1
            )
            logger.info(f"✅ Connected to Kafka broker at {self.bootstrap_servers}")
        
        except Exception as e:
            logger.error(f"❌ Failed to connect to Kafka: {e}")
            raise
        
    
    def send_sensor_data(self,topic:str, data:Dict):
        
        try:
            machine_id = data.get("machine_id")
            future = self.producer.send(
                topic,
                key = machine_id,
                value=data
            )
            
            record_metadata = future.get(timeout = 10)
            logger.info(
                f"Sent to {topic} | Machine: {machine_id} | "
                f"Temp: {data['sensors']['temperature']}°C | "
                f"Risk: {data['metadata']['failure_risk']}"
            )
            
            return record_metadata
        
        except Exception as e:
            logger.error(f"❌ Error sending data: {e}")
            raise
    
    def send_failure_alert(self, topic: str, alert: Dict):
        """Send failure alert to dedicated topic"""
        try:
            future = self.producer.send(topic, value=alert)
            record_metadata = future.get(timeout=10)
            logger.warning(f"⚠️  ALERT sent to {topic}: {alert['alert_type']}")
            return record_metadata
        except Exception as e:
            logger.error(f"❌ Error sending alert: {e}")
            raise
        
    
    def close(self):
        """Close producer connection"""
        if self.producer:
            self.producer.flush()
            self.producer.close()
            logger.info("🔌 Kafka producer closed")
 