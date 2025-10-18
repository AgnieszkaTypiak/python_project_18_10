import requests
from .exceptions import DownloadFileError, NotFoundError, AccessDeniedError

def download_file(url: str, filename: str = "latest.csv"):
    """
    Funkcja do pobierania i zapisywania pliku pod podaną nazwą lub pod nazwą domyślną latest.csv.
    """
    try:
        response = requests.get(url, stream=True)
        
        if response.status_code == 404:
            raise NotFoundError()
        elif response.status_code == 403:
            raise AccessDeniedError()   

        response.raise_for_status()    

        with open(filename, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)

    except requests.exceptions.RequestException as e:
        print("Error: {e}")
    else:
        print(f"File saved as: {filename}")    
