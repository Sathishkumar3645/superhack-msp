# superhack-msp

## Steps to start the project
1. Clone the repository:
   ```bash
   git clone https://github.com/Sathishkumar3645/superhack-msp.git
   ```

2. Navigate to the project directory:
   ```bash
    cd superhack-msp
    ```

3. Install the uv package installer:
    - MAC OS / LINUX
    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```
    - WINDOWS
    ```powershell
    powershell -c "irm https://astral.sh/uv/install.ps1 | more"
    ```

4. Install the required dependencies:
   ```bash
   uv install
    ```

5. Set up environment variables:
   - Create a `.env` file in the root directory of the project.
   - Add the following line to the `.env` file:

        GOOGLE_API_KEY=YOUR_GOOGLE_API
    - Replace `YOUR_GOOGLE_API` with your actual Google API key.

6. Activate the virtual environment:

    - MAC OS / LINUX
   ```bash
   source .venv/bin/activate
   ```

   - WINDOWS
   ```powershell
    .\.venv\Scripts\activate
    ```

7. Start the FastAPI server:
    ```bash
    uvicorn main:app --reload --port 8000
    ```

8. Start the AGENT server:
    ```bash
    python agents/__init__.py
    ```

## Usage
- You can send POST requests to the `/send_message` endpoint with a JSON payload containing the `query` field.
- Example using `curl`:
   ```bash
    curl -X POST "http://localhost:8000/send_message" -H "Content-Type: application/json" -d '{"query": "Your message here"}'
    ```