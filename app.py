from flask import Flask, render_template, request, jsonify
from transformers import pipeline

app = Flask(__name__)

story_bot = pipeline("text-generation", model="gpt2-medium")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.get_json()
    topic = data.get("topic", "").strip()

    if not topic:
        return jsonify({"story": "Please enter a topic for the story."})

    
    prompt = f"Once upon a time, there was a boy who {topic}. One day, something amazing happened:"

   
    result = story_bot(
    f"Write a short, magical story in 3 paragraphs about {topic}. Make it creative and emotional.\n\nOnce upon a time,",
    max_length=800,
    min_length=250,
    temperature=0.8,
    top_p=0.9,
    repetition_penalty=1.3,
    do_sample=True,
    num_return_sequences=1,
    pad_token_id=50256,   
)

    story = result[0]["generated_text"]

    # Post-process: ensure it ends neatly
    if len(story) > len(prompt):
        story = story.strip().split(".")
        story = ". ".join(story[:10]) + "."

    return jsonify({"story": story})

if __name__ == '__main__':
    app.run(debug=True)


