import requests
from frogcom_ui.dto.prompt import GenerateResponse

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

def send_prompt(prompt_text: str) -> GenerateResponse:
    """
    Send a prompt to the backend to generate a response.

    Args:
        prompt_text (str): The text of the prompt to be sent to the backend.

    Returns:
        GenerateResponse: The response from the backend, containing the generated text and other information about the response.

    Raises:
        requests.exceptions.RequestException: If the request to the backend fails.
    """
    payload = {
        "prompt": prompt_text,
        # "max_tokens": 512,
        # "temperature": 0.7,
        # "top_p": 0.95,
    }

    response = requests.post(
        f"{BACKEND_URL}/prompt",
        json=payload,
        headers={"Content-Type": "application/json"},
        timeout=300,
    )
    response.raise_for_status()
    return response.json()