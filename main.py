from boltiotai import openai
import os
from flask import Flask, render_template_string, request, Response

openai.api_key = os.environ.get("BOLTAI_API_KEY")

app = Flask(__name__)


def generate_tutorial(components):
    try:
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful assistant"
                },
                {
                    "role": "user",
                    "content": (
                        "Suggest a recipe using the items listed as available. "
                        "Make sure you have a nice name for this recipe listed at the start. "
                        "Also, include a funny version of the name of the recipe on the following line. "
                        "Then share the recipe in a step-by-step manner. "
                        "In the end, write a fun fact about the recipe or any of the items used in the recipe. "
                        f"Here are the items available: {components}, "
                        "Haldi, Chilly Powder, Tomato Ketchup, Water, Garam Masala, Oil"
                    )
                }
            ]
        )

        if isinstance(response, dict):
            return response["choices"][0]["message"]["content"]
        else:
            return response.choices[0].message.content

    except Exception as e:
        return f" Error while generating recipe: {str(e)}"


@app.route("/", methods=["GET"])
def home():
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Custom Recipe Generator</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha1/dist/css/bootstrap.min.css" rel="stylesheet">
        <script>
            async function generateTutorial() {
                const output = document.getElementById("output");
                output.textContent = " Cooking a recipe for you... Please wait!";

                const response = await fetch("/generate", {
                    method: "POST",
                    body: new FormData(document.getElementById("tutorial-form"))
                });

                const text = await response.text();
                output.textContent = text;
            }

            function copyToClipboard() {
                const output = document.getElementById("output");
                const textarea = document.createElement("textarea");
                textarea.value = output.textContent;
                document.body.appendChild(textarea);
                textarea.select();
                document.execCommand("copy");
                document.body.removeChild(textarea);
                alert("Copied to clipboard!");
            }
        </script>
    </head>
    <body>
        <div class="container mt-5">
            <h1 class="mb-4"> Custom Recipe Tutorial Generator</h1>

            <form id="tutorial-form" onsubmit="event.preventDefault(); generateTutorial();">
                <div class="mb-3">
                    <label class="form-label">Ingredients / Items you have</label>
                    <input
                        type="text"
                        class="form-control"
                        name="components"
                        placeholder="e.g. Bread, potato, onion"
                        required
                    >
                </div>
                <button type="submit" class="btn btn-primary">
                    Generate Recipe
                </button>
            </form>

            <div class="card mt-4">
                <div class="card-header d-flex justify-content-between align-items-center">
                    Output
                    <button class="btn btn-secondary btn-sm" onclick="copyToClipboard()">Copy</button>
                </div>
                <div class="card-body">
                    <pre id="output" style="white-space: pre-wrap;"></pre>
                </div>
            </div>
        </div>
    </body>
    </html>
    """)

@app.route("/generate", methods=["POST"])
def generate():
    components = request.form.get("components", "")
    result = generate_tutorial(components)
    return Response(result, mimetype="text/plain")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
