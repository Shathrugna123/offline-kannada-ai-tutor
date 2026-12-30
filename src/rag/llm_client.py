import requests


LLM_URL = "http://127.0.0.1:8080/v1/chat/completions"


def generate_answer(prompt):

    payload = {
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.2,
        "max_tokens": 300,
        "stream": False
    }

    try:
        response = requests.post(
            LLM_URL,
            json=payload,
            timeout=180
        )

        response.raise_for_status()

        result = response.json()

        answer = result["choices"][0]["message"]["content"]

        return answer.strip()

    except requests.exceptions.RequestException as error:
        print("LLM API Error:", error)
        return None


if __name__ == "__main__":

    prompt = """
    ನೀನು ಕನ್ನಡ ವಿಜ್ಞಾನ ಶಿಕ್ಷಕ.

    ಸೂರ್ಯನ ಶಾಖದಿಂದ ನೀರು ಬಿಸಿಯಾಗಿ ನೀರಾವಿಯಾಗಿ ಬದಲಾಗುತ್ತದೆ.
    ಇದನ್ನು ಆವಿಯಾಗುವಿಕೆ ಎನ್ನುತ್ತಾರೆ.

    ನೀರಿನ ಆವಿಯಾಗುವಿಕೆ ಹೇಗೆ ನಡೆಯುತ್ತದೆ?
    """

    answer = generate_answer(prompt)

    print("\n===== MODEL ANSWER =====\n")
    print(answer)
