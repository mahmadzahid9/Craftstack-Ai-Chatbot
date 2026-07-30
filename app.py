from tools import get_gold_price
from search import web_search
from flask import Flask, render_template, request, jsonify
from huggingface_hub import InferenceClient
import os
from dotenv import load_dotenv


LIVE_KEYWORDS = [
    "today",
    "latest",
    "current",
    "weather",
    "gold",
    "bitcoin",
    "stock",
    "price",
    "news",
    "live",
    "score",
    "who won",
    "temperature"
]


app = Flask(__name__)


# ==========================
# Hugging Face Setup
# ==========================

load_dotenv(override=True)

HF_TOKEN = os.getenv("HF_TOKEN")

if not HF_TOKEN:
    raise ValueError("HF_TOKEN not found in .env file")

print("TOKEN LENGTH:", len(HF_TOKEN))
print("TOKEN END:", HF_TOKEN[-10:])
print("HF_TOKEN:", HF_TOKEN[:10])


client = InferenceClient(
    token=HF_TOKEN
)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    try:

        data = request.get_json()
        message = data["message"]

        print(f"\nUser: {message}")


        # ==========================
        # Gold questions -> Gold API
        # ==========================

        if "gold" in message.lower():

            print("\nFetching Gold API...\n")

            live_data = get_gold_price()

            print("=" * 80)
            print("GOLD API DATA")
            print("=" * 80)
            print(live_data)
            print("=" * 80)


            messages = [
                {
                    "role": "system",
                    "content": f"""
You are Qwen AI.

The following contains LIVE gold market data.

If the user asks for the gold price in Pakistan:

- Use the USD to PKR exchange rate provided.
- 1 troy ounce = 31.1035 grams.
- 1 tola = 11.6638 grams.
- Calculate the price yourself.
- Give the final answer in PKR.
- Mention that it is an estimated value based on the live international gold price.

If the user asks for the international gold price, answer directly.

Live Data:

{live_data}
"""
                },
                {
                    "role": "user",
                    "content": message
                }
            ]


        # ==========================
        # Other live questions
        # ==========================

        elif any(keyword in message.lower() for keyword in LIVE_KEYWORDS):

            print("\nSearching DuckDuckGo...\n")

            internet_info = web_search(message)

            print("=" * 80)
            print("SEARCH RESULTS")
            print("=" * 80)
            print(internet_info)
            print("=" * 80)


            messages = [
                {
                    "role": "system",
                    "content": f"""
You are Qwen AI.

The following information was retrieved from the internet.

Answer ONLY using this information.

If prices or values are present, include them.

Do NOT say:
- "I don't have access to live data."
- "I couldn't find the information."

Unless the search results are empty.

Internet Search Results:

{internet_info}
"""
                },
                {
                    "role": "user",
                    "content": message
                }
            ]


        # ==========================
        # Normal conversation
        # ==========================

        else:

            messages = [
                {
                    "role": "user",
                    "content": message
                }
            ]


        print("Calling Hugging Face...")

        completion = client.chat.completions.create(
            model="Qwen/Qwen2.5-7B-Instruct",
            messages=messages,
            max_tokens=512,
            temperature=0.7
        )


        response = completion.choices[0].message.content

        print("\nBot:", response)


        return jsonify({
            "response": response
        })


    except Exception as e:

        print("\nERROR:", e)

        return jsonify({
            "response": str(e)
        })


if __name__ == "__main__":
    app.run(debug=False)