# langHelloWorld

A Python CLI app scaffolded to call APIs from various LLM providers. Ready for containerization with Docker.

## Getting Started

1. (Recommended) Create a virtual environment:
   ```sh
   python3 -m venv venv
   source venv/bin/activate
   ```
2. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```
3. Run the app:
   ```sh
   python main.py
   ```

## Containerization

To build and run with Docker:
```sh
docker build -t lang-hello-world .
docker run --rm lang-hello-world
```
