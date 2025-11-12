# 🌳 Creative Story Generator using GPT-2

### 🧠 About the Project
The **Creative Story Generator** is a Generative AI-based web application that creates unique, imaginative short stories based on user-given prompts.  
It uses **GPT-2 Medium**, a transformer-based deep learning model from Hugging Face, to generate natural, coherent, and creative stories dynamically.

---

## 🚀 Features
- ✨ Generates creative 2–3 paragraph stories from a single topic.
- 💬 Takes user input through a simple, elegant web interface.
- ⚙️ Powered by **Hugging Face Transformers** and **GPT-2 Medium** model.
- 🌐 Built with **Python**, **Flask**, **HTML**, and **CSS**.
- 📜 Provides real-time story generation and instant display.

---

## 🧰 Tech Stack

- HTML, CSS
- Python, Flask
- GPT-2 Medium (`transformers` library)
- Hugging Face Transformers

---

## ⚙️ How It Works
1. The user enters a story topic (e.g., *“a boy who finds a talking tree”*).  
2. Flask receives the input and passes it as a prompt to GPT-2.  
3. The model generates a complete short story using text-generation.  
4. Flask returns the generated story, which is displayed instantly in the browser.

---

## 🖼️ Example Output

**Input:**

discovers a talking tree that helps him find his way home

**Output:**

Once upon a time, there was a boy who discovered a talking tree deep in the forest. The tree spoke in whispers that only the wind could carry, telling stories of forgotten lands and hidden stars. The boy listened every day, learning the language of the forest. When he finally found his way home, he carried the tree’s voice in his heart forever.

---

## 🧩 Project Structure
```bash
# Clone the repository
git clone https://github.com/Muskan156/Story_Generator.git
cd Story_Generator

# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate     # For Windows

# Install dependencies
pip install flask torch transformers

# Run the Flask app
python app.py
Visit your app at 👉 http://127.0.0.1:5000
