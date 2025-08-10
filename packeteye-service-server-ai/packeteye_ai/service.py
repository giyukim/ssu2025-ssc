import redis
import json
import joblib
import pandas as pd
import os

from .exception import RedisDataNotFoundException
from .constants import CLASSIFICATION_RESULT, CLASSIFICATION_RESULT_REV, X_KEYS_0, X_KEYS_1, X_COLS

pwd_root = os.path.dirname(__file__)
MODEL_PATH: str = os.path.join(pwd_root, "model.joblib")
ENCODER_PATH: str = os.path.join(pwd_root, "label_encoder.joblib")



model = joblib.load(MODEL_PATH)
label_encoder = joblib.load(ENCODER_PATH)

def predict (uuid: str, item: dict) -> int:

    X_raw = []
    for k in X_KEYS_0:
        if (k == "service" and (item[k] == '-' or item[k] == '')):
            X_raw.append("other")
        else:
            X_raw.append(item[k])
    X_raw.append(0)
    for k in X_KEYS_1:
        X_raw.append(item[k])

    X_df = pd.DataFrame([X_raw], columns=X_COLS)

    predict = model.predict(X_df)
    predict_encoded_str: str = str(label_encoder.inverse_transform(predict)[0]).upper()

    predict_encoded: int = -1
    if (predict_encoded_str in CLASSIFICATION_RESULT_REV):
        predict_encoded = CLASSIFICATION_RESULT_REV[predict_encoded_str]

    return predict_encoded
    

def loop (session: redis.Redis) -> None:
    while True:
        try:

            source_queue, item_queue = session.blpop("packeteye.c.que")

            if item_queue:
                uuid: str = bytes(item_queue).decode("utf-8")
                
                print(f"[LOG] {uuid} : begin prediction session")

                item = session.hget("packeteye.c.req", uuid)
                if not item: raise RedisDataNotFoundException()
                dict_item = dict(json.loads(item))

                print(f"[LOG] {uuid} prediction request data : {dict_item}")
                print(f"[LOG] {uuid} : prediction begin")

                result = predict(str(item_queue), dict_item)
                session.hset("packeteye.c.res", uuid.upper(), result)

                print(f"[LOG] {uuid} : prediction complete - result {CLASSIFICATION_RESULT[result]}({result})")

                print(f"[LOG] {uuid} : end prediction session")

        except RedisDataNotFoundException as e:
            print(f"[ERROR] cannot find Request Data")

        except ConnectionError as e:
            print(f"[Redis] Connection Error : {e}")
            break

        except Exception as e:
            print(f"[Server] Unhandled Error : {e}")
            break