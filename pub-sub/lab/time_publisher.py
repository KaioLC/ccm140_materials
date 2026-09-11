import zmq
from time import time, sleep
from datetime import datetime

context = zmq.Context()
pub = context.socket(zmq.PUB)
pub.connect("tcp://proxy_lab:5555")

while True:
    message = f"TIME: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    print(f"message: {message}", flush=True)
    pub.send_string(message)
    sleep(1)

pub.close()
context.close()
