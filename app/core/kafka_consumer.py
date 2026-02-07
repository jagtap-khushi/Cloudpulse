from kafka import KafkaConsumer, KafkaProducer
import json
import structlog
from typing import Callable
from config.settings import get_settings

logger = structlog.get_logger()
settings = get_settings()

class KafkaConsumer:
    def __init__(self, topic: str, group_id: str):
        self.topic = topic
        self.group_id = group_id
        self.consumer = KafkaConsumer(
            topic,
            bootstrap_servers=settings.KAFKA_BOOTSTRAP_SERVERS,
            group_id=group_id,
            value_deserializer=lambda m: json.loads(m.decode('utf-8')),
            auto_offset_reset='earliest',
            enable_auto_commit=True
        )
        self.producer = KafkaProducer(
            bootstrap_servers=settings.KAFKA_BOOTSTRAP_SERVERS,
            value_serializer=lambda v: json.dumps(v).encode('utf-8')
        )
    
    async def consume(self, handler: Callable):
        logger.info("kafka_consumer_started", topic=self.topic)
        for message in self.consumer:
            try:
                await handler(message.value)
                logger.info("message_processed", topic=self.topic, partition=message.partition)
            except Exception as e:
                logger.error("message_processing_failed", error=str(e), message=message.value)
                self.producer.send(f"{self.topic}-dlq", message.value)
    
    def publish_event(self, topic: str, event: dict):
        self.producer.send(topic, event)
        logger.info("event_published", topic=topic, event_type=event.get('type'))
    
    def close(self):
        self.consumer.close()
        self.producer.close()
