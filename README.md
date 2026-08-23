# HR Onboarding Expert Chatbot

A local HR onboarding assistant with a FastAPI backend and a single-page chat UI.

## Setup

1. Create the virtual environment:
   ```powershell
   python -m venv .venv
   ```
2. Install dependencies:
   ```powershell
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```
3. Update the environment values in `.env` with your Azure AI Foundry deployment values:
   ```env
   AZURE_ENDPOINT=https://<your-resource>.services.ai.azure.com/openai/v1
   AZURE_DEPLOYMENT=gpt-5-mini
   AZURE_API_KEY=paste-your-key
   ```
4. Start the app:
   ```powershell
   .\.venv\Scripts\python.exe -m uvicorn app:app --reload --port 8000
   ```
5. Open http://localhost:8000

## Troubleshooting

1. `uvicorn --reload` watches `.py` files but not `.env`.
   - After changing `.env`, fully stop the running server with `Ctrl+C` and restart the `uvicorn` command.

2. A `401` error like `Access denied due to invalid subscription key or wrong API endpoint` means Azure rejected the request.
   - Check the terminal logs for the real exception, then verify the key and endpoint match the new project's deployment page exactly.

3. Quick PowerShell test to isolate backend issues from the browser UI:
   ```powershell
   Invoke-RestMethod -Uri http://localhost:8000/chat -Method Post -ContentType 'application/json' -Body '{"messages":[{"role":"user","content":"hi"}]}'
   ```

## Notes

- The app uses a single system prompt that instructs the model to answer general HR onboarding questions, direct sensitive matters to HR, and never invent policies or personal data.
- The API key is read from the environment and should never be hardcoded in source files.
