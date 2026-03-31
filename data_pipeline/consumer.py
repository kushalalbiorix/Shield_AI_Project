from kafka import KafkaConsumer
import json
import logging
import csv
import os
import uuid

# Setup Logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

filename = f"sensor_data_{uuid.uuid4().hex[:8]}.csv"
batch_size = 100
buffer = []


def write_buffer_to_csv(data_buffer):
    """Helper to append the buffer to the CSV file"""
    file_exists = os.path.isfile(filename)
    
    with open(filename, 'a', newline='') as csvfile:
        # Define the headers based on your data structure
        fieldnames = ['machine_id', 'timestamp', 'temperature', 'vibration', 'pressure', 'rpm', 'failure_risk','operating_hours']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        if not file_exists:
            writer.writeheader()
        
        for entry in data_buffer:
            writer.writerow(entry)
    
    logger.info(f"💾 Batch of {len(data_buffer)} saved to {filename}")
    

def consume_sensor_data(topic='machine_sensors', bootstrap_servers=['localhost:9092']):
    logger.info(f"🎧 Starting consumer for topic: {topic}")
    global buffer
    message_count = 0
    
    
    try:
        consumer = KafkaConsumer(
            topic,
            bootstrap_servers=bootstrap_servers,
            auto_offset_reset='earliest',
            enable_auto_commit=False,  # CHANGED: We will commit manually
            group_id='test_consumer_group',
            value_deserializer=lambda m: json.loads(m.decode('utf-8'))
        )
        
        logger.info(f"✅ Connected to Group: test_consumer_group | File: {filename}")
        for message in consumer:
            data = message.value
            message_count += 1
            # 1. Extract and Flatten data for CSV
           
            machine_id = data.get('machine_id', 'N/A')
            timestamp = data.get('timestamp', 'N/A')
            sensors = data.get('sensors', {})
            metadata = data.get('metadata', {})
            csv_entry = {
                'machine_id': data.get('machine_id', 'N/A'),
                'timestamp': data.get('timestamp', 'N/A'),
                'temperature': sensors.get('temperature', 'N/A'),
                'vibration': sensors.get('vibration', 'N/A'),
                'pressure': sensors.get('pressure', 'N/A'),
                'rpm': sensors.get('rpm', 'N/A'),
                'failure_risk': metadata.get('failure_risk', 'N/A'),
                'operating_hours': metadata.get('operating_hours')
            }
            buffer.append(csv_entry)
            # Logging progress every message (optional, can be noisy)
            if message_count % 10 == 0:
                logger.info(f"Processed {message_count} messages... (Buffer: {len(buffer)}/{batch_size})")

            # 3. If batch is full, write and commit
            if len(buffer) >= batch_size:
                write_buffer_to_csv(buffer)
                
                # Tell Kafka we have successfully processed and saved this batch
                consumer.commit() 
                buffer.clear()
        
        
    except KeyboardInterrupt:
        logger.info("\n Stopping consumer...")
    except Exception as e:
        logger.error(f" Error: {e}")
    finally:
        # 4. Final Cleanup: Write remaining messages before closing
        if buffer:
            logger.info("Writing remaining messages to CSV before shutdown...")
            write_buffer_to_csv(buffer)
            consumer.commit()
        
        consumer.close()
        logger.info(f"👋 Consumer stopped. Total processed: {message_count}")

if __name__ == "__main__":
    consume_sensor_data()