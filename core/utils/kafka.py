from kafka import KafkaProducer
import json
import logging

logger = logging.getLogger(__name__)

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

def publish_event(topic, data):
    try:
        producer.send(topic, data)
        producer.flush()
    except Exception as e:
        logger.error(f"Kafka publish failed: {e}")

