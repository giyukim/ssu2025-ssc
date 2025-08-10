import redis
from redis.exceptions import ConnectionError

from .redis_utils import redis_pool
from .service import loop

db = redis.Redis(connection_pool=redis_pool)

def run_app():
    loop(session=db)