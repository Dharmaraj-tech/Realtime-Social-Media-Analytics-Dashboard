import random
import time

posts = [
    "I love this product!",
    "Worst experience ever 😡",
    "Amazing service and support",
    "Not satisfied with quality",
    "This brand is trending 🔥",
    "Very happy with the results",
    "Bad customer service",
    "Absolutely fantastic!"
]

def stream_data():
    while True:
        yield {
            "post": random.choice(posts),
            "likes": random.randint(0, 500),
            "shares": random.randint(0, 200),
            "comments": random.randint(0, 100),
            "timestamp": time.strftime("%H:%M:%S")
        }
        time.sleep(2)
