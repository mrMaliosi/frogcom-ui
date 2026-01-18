import requests

BACKEND_URL = "http://localhost:8000"


def send_files(paths):
    files = []
    for path in paths:
        files.append(
            ("files", (path.split("/")[-1], open(path, "rb")))
        )

    response = requests.post(f"{BACKEND_URL}/extract-batch", files=files)
    response.raise_for_status()
    return response.json()


def send_prompt(code: str, filename: str):
    files = {
        "file": (filename, code.encode("utf-8"), "text/plain")
    }

    response = requests.post(
        f"{BACKEND_URL}/prompt",
        files=files,
        timeout=30,
    )
    response.raise_for_status()
    return response.json()