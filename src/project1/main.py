import requests
import time
from .exceptions import DownloadFileError, NotFoundError, AccessDeniedError
from .downloader import download_file 
from .etl import process_csv

def timing_decorator(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        elapsed = end_time - start_time
        print(f"Function '{func.__name__}' executed in {elapsed:.4f} seconds")
        return result
    return wrapper    

@timing_decorator
def download_and_process(url: str, filename: str = "latest.csv"):
    try:
        download_file(url, filename)
        process_csv(filename)
    except DownloadFileError as e:
        print(f"Error: {e}")


def run_program():
    url = "https://oleksandr-fedoruk.com/wp-content/uploads/2025/10/sample.csv"
    download_and_process(url)
       
if __name__ == "__main__":
    run_program()
