#!/usr/bin/python3

import argparse
import requests
import sys

OLLAMA_URL = "http://localhost:11434/api/chat"
DEFAULT_MODEL = "llama3.2"


def get_response(query, model):
    payload = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": "Be precise and concise."
            },
            {
                "role": "user",
                "content": query
            }
        ],
        "stream": False
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=300
        )

        response.raise_for_status()

        result = response.json()

        return result["message"]["content"]

    except requests.exceptions.ConnectionError:
        print("\nERROR: Ollama is not running.")
        print("Start Ollama with:")
        print("    ollama run llama3.2")
        sys.exit(1)

    except requests.exceptions.Timeout:
        print("\nERROR: Ollama took too long to respond.")
        sys.exit(1)

    except requests.exceptions.RequestException as e:
        print(f"\nERROR communicating with Ollama: {e}")
        sys.exit(1)


def main():

    parser = argparse.ArgumentParser(
        description="Free local AI CLI using Ollama"
    )

    parser.add_argument(
        "query",
        type=str,
        help="The question you want to ask"
    )

    parser.add_argument(
        "-m",
        "--model",
        type=str,
        default=DEFAULT_MODEL,
        help=f"Ollama model (default: {DEFAULT_MODEL})"
    )

    args = parser.parse_args()

    print("\nAI Response:\n")

    answer = get_response(
        args.query,
        args.model
    )

    print(answer)


if __name__ == "__main__":
    main()
    