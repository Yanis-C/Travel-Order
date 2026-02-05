import requests

def getNLPList():
    try:
        response = requests.get("http://127.0.0.1:8000/nlpList")
        if response.status_code == 200:
            return response.json().get("models", {})
        else:
            print(f"Error fetching models: {response.status_code}")
            return {}
    except Exception as e:
        print(f"Exception fetching models: {e}")
        return {}


def callAskNLP(text: str, model_name: str):
    try:
        response = requests.post(
            "http://localhost:8000/askNLP",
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


def callAskNLPBatch(sentences: list[str], model_name: str):
    try:
        response = requests.post(
            "http://localhost:8000/askNLPBatch",
            json={
                "sentences": sentences,
                "model": model_name,
            }
        )

        print(f"Batch response status code: {response.status_code}")
        
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Error: Received status code {response.status_code}")
            return {"error": f"Status code {response.status_code}"}
    except Exception as e:
        print(f"Exception during batch API call: {e}")
        return {"error": str(e)}