import runpod
import time

def handler(event):
    input_data = event["input"]
    
    # simulate some work
    time.sleep(2)
    
    # just echo back whatever was sent
    return {"received": input_data, "message": "hello from runpod"}

runpod.serverless.start({"handler": handler})
