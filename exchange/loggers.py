import logging
from logging import LogRecord
from kafka import KafkaProducer
import json
import os

transaction_logger = logging.getLogger('transaction')
transaction_logger.setLevel(logging.DEBUG)


class StaticFieldFilter(logging.Filter):
    """
    Python logging filter that adds the given static contextual information
    in the ``fields`` dictionary to all logging records.
    """

    static_fields = {}

    def __init__(self, name='', fields=None):

        super().__init__(name)
        if fields is not None:
            self.static_fields = fields

    def filter(self, record: LogRecord):
        for k, v in self.static_fields.items():
            setattr(record, k, v)
        return True


class DynamicFieldFilter(StaticFieldFilter):

    @staticmethod
    def set_fields(data):
        DynamicFieldFilter.static_fields = data
        return DynamicFieldFilter

    @staticmethod
    def clear_fields():
        DynamicFieldFilter.static_fields = {}
        return DynamicFieldFilter

    @staticmethod
    def add_field(name, value, clear=True):
        if clear:
            DynamicFieldFilter.clear_fields()
        DynamicFieldFilter.static_fields[name] = value
        return DynamicFieldFilter

class DynamicFieldFilter(StaticFieldFilter):

    @staticmethod
    def set_fields(data):
        DynamicFieldFilter.static_fields = data
        return DynamicFieldFilter

    @staticmethod
    def clear_fields():
        DynamicFieldFilter.static_fields = {}
        return DynamicFieldFilter

    @staticmethod
    def add_field(name, value, clear=True):
        if clear:
            DynamicFieldFilter.clear_fields()
        DynamicFieldFilter.static_fields[name] = value
        return DynamicFieldFilter

    def filter(self, record: LogRecord):
        result = super().filter(record)
        DynamicFieldFilter.clear_fields()
        return result


class KafkaLoggingHandler(logging.Handler):
    def __init__(self, topic, bootstrap_servers=None):
        super().__init__()
        self.topic = topic
        self.bootstrap_servers = bootstrap_servers or os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'localhost:9092')
        self.producer = KafkaProducer(
            bootstrap_servers=self.bootstrap_servers,
            value_serializer=lambda v: json.dumps(v).encode('utf-8')
        )

    def emit(self, record):
        try:
            log_entry = {
                'timestamp': record.created,
                'level': record.levelname,
                'logger': record.name,
                'message': record.getMessage(),
                'module': record.module,
                'funcName': record.funcName,
                'lineno': record.lineno,
            }
            # Add any extra fields from the record
            for key, value in record.__dict__.items():
                if key not in ['name', 'msg', 'args', 'levelname', 'levelno', 'pathname', 'filename', 'module', 'exc_info', 'exc_text', 'stack_info', 'lineno', 'funcName', 'created', 'msecs', 'relativeCreated', 'thread', 'threadName', 'processName', 'process', 'getMessage']:
                    log_entry[key] = value
            self.producer.send(self.topic, log_entry)
        except Exception as e:
            # If Kafka fails, fall back to stderr
            import sys
            sys.stderr.write(f'Kafka logging failed: {e}\n')
