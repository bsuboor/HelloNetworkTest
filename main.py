from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
async def root():
    return """
        <!DOCTYPE html>
        <html>
        <head>
            <title>My Deployment Test</title>
        </head>
        <body>
            <h1>Deployment test</h1>
            <p>If you can see this, the server is running.</p>

            <button onclick="showMessage()">Click me</button>
            <p id="message"></p>

            <script>
            function showMessage() {
                document.getElementById("message").textContent = "The browser ran the JavaScript.";
            }
            </script>
        </body>
        </html>
    """
    