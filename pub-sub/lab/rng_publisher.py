import zmq
from time import time, sleep
from random import randint

context = zmq.Context()
pub = context.socket(zmq.PUB)
pub.connect("tcp://proxy_lab:5555")

while True:
    message = f"NUMBER: {randint(1,6)}"
    print(f"message: {message}", flush=True)
    pub.send_string(message)
    sleep(1)

pub.close()
context.close()
