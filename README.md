# WhatsApp Webhook (Python + FastAPI)

A minimal Python project for a WhatsApp Cloud API webhook.

## Prerequisites

- [Python 3.8+](https://www.python.org/downloads/)

## Setup

1.  **Clone/Open the project**
    ```bash
    cd whatsapp-webhook
    ```

2.  **Create a Virtual Environment**
    ```bash
    # Windows
    python -m venv venv
    venv\Scripts\activate

    # macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure Environment**
    - Copy `.env.example` to `.env`.
    - Edit `.env` and set `VERIFY_TOKEN` to your preferred token.
    ```bash
    cp .env.example .env
    ```

## Run

Start the server with hot-reload:

```bash
uvicorn main:app --reload --port 8000
```

The server will be running at `http://localhost:8000`.

## Webhook Endpoints

-   **Verification (GET):** `http://localhost:8000/webhook`
-   **Message Receiver (POST):** `http://localhost:8000/webhook`

## Expose to Internet (ngrok)

To make your local webhook accessible to WhatsApp, use [ngrok](https://ngrok.com/):

```bash
ngrok http 8000
```

Copy the HTTPS URL provided by ngrok (e.g., `https://random-id.ngrok-free.app`) and use it in your WhatsApp App Dashboard:
-   **Callback URL:** `https://random-id.ngrok-free.app/webhook`
-   **Verify Token:** The value you set in `.env`
