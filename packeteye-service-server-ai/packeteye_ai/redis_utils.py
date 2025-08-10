import redis
from . import config

redis_pool = redis.ConnectionPool(
    host=config.REDIS_HOST,
    port=config.REDIS_PORT,
    db=0,
    username=config.REDIS_USERNAME,
    password=config.REDIS_PASSWORD,
)