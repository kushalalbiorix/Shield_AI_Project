from kafka.admin import KafkaAdminClient, NewTopic
from kafka.errors import TopicAlreadyExistsError
import logging
import time


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def create_topics(bootstrap_servers = ['localhost:9092']):
    logger.info("⏳ Waiting for Kafka broker to be ready...")
    time.sleep(5)
    
    
    try:
        admin_client = KafkaAdminClient(
            bootstrap_servers= bootstrap_servers,
            client_id='topic_creator'
            
        )
        
        
        topics = [
            NewTopic(
                name='machine_sensors',
                num_partitions=3,
                replication_factor=1,
                topic_configs={
                    'retention.ms': '604800000',  # 7 days
                    'compression.type': 'gzip'
                }
            ),
            
            NewTopic(
                name='failure_alerts',
                num_partitions=2,
                replication_factor=1,
                topic_configs={
                    'retention.ms': '2592000000',  # 30 days
                    'compression.type': 'gzip'
                }
            )
            
        ]
        # Create topics
        logger.info("🔧 Creating Kafka topics...")
        admin_client.create_topics(new_topics=topics, validate_only=False)
        
        logger.info("✅ Topics created successfully:")
        logger.info("   📊 machine_sensors (3 partitions, 7 day retention)")
        logger.info("   ⚠️  failure_alerts (2 partitions, 30 day retention)")
        
        admin_client.close()
        
    except TopicAlreadyExistsError:
        logger.warning("⚠️  Topics already exist - skipping creation")
    except Exception as e:
        logger.error(f"❌ Error creating topics: {e}")
        raise
    

if __name__ == "__main__":
    logger.info("🚀 Kafka Topic Setup (Zone 2)")
    create_topics()
    logger.info("✨ Setup complete!")