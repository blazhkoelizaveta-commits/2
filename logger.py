import time
import sys

class Logger:
    @staticmethod
    def log(message: str):
        print(f"[{time.strftime('%H:%M:%S')}] {message}", file=sys.stdout)