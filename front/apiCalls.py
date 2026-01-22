import requests

def callAskSpacy(text: str, model_name: str):
    try:
        response = requests.post(
            "http://localhost:8000/askSpacy",
            json={
                "text": text,
                "model": model_name,
            }
        )

        print(f"Response status code: {response.status_code}")
        
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Error: Received status code {response.status_code}")
            return {"error": f"Status code {response.status_code}"}
    except Exception as e:
        print(f"Exception during API call: {e}")
        return {"error": str(e)}