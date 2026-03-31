
from kafka import KafkaConsumer
import json
import logging
import csv
import os
import uuid


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


filename = f"sensor_data_{uuid.uuid4().hex[:8]}.csv"
batch_size = 100
buffer = []


def consume_sensor_data(topic='machine_sensors',bootstrap_servers = ['localhost:9092']):
    
    logger.info(f"🎧 Starting consumer for topic: {topic}")
    
    
    try:
        consumer = KafkaConsumer(
            topic,
            bootstrap_servers=bootstrap_servers,
            auto_offset_reset='earliest',
            enable_auto_commit=True,
            group_id='test_consumer_group',
            value_deserializer=lambda m: json.loads(m.decode('utf-8'))
        )
        logger.info("✅ Consumer connected - waiting for messages...")
        logger.info("Press Ctrl+C to stop\n")
        message_count = 0
        
        for message in consumer:
            data = message.value
            message_count += 1
            
             # Extract key fields
            machine_id = data.get('machine_id', 'N/A')
            timestamp = data.get('timestamp', 'N/A')
            sensors = data.get('sensors', {})
            metadata = data.get('metadata', {})
            
            # Display formatted output
            logger.info(f"{'='*60}")
            logger.info(f"Message #{message_count} | Partition: {message.partition} | Offset: {message.offset}")
            logger.info(f"Machine: {machine_id} | Time: {timestamp}")
            logger.info(f"Sensors:")
            logger.info(f"  🌡️  Temperature: {sensors.get('temperature', 'N/A')}°C")
            logger.info(f"  📳 Vibration: {sensors.get('vibration', 'N/A')} mm/s")
            logger.info(f"  💨 Pressure: {sensors.get('pressure', 'N/A')} PSI")
            logger.info(f"  ⚙️  RPM: {sensors.get('rpm', 'N/A')}")
            logger.info(f"Risk Level: {metadata.get('failure_risk', 'N/A')}")
            logger.info(f"Operating Hours: {metadata.get('operating_hours', 'N/A')}")
            
    except KeyboardInterrupt:
        logger.info("\n⏹️  Stopping consumer...")
    except Exception as e:
        logger.error(f"❌ Error: {e}")
    finally:
        consumer.close()
        logger.info(f"👋 Consumer stopped. Total messages: {message_count}")
 


 
if __name__ == "__main__":
    consume_sensor_data()