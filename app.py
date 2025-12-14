from flask import Flask, render_template, request, redirect
import json
import os

app = Flask(__name__)

STORY_FILE = "stories.json"

def load_stories():
    if os.path.exists(STORY_FILE):
        with open(STORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_stories(stories):
    with open(STORY_FILE, "w", encoding="utf-8") as f:
        json.dump(stories, f, indent=4, ensure_ascii=False)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/stories")
def story_list():
    stories = load_stories()
    return render_template("stories.html", stories=stories)

@app.route("/add", methods=["GET", "POST"])
def add_story():
    if request.method == "POST":
        title = request.form["title"]
        content = request.form["content"]

        stories = load_stories()
        stories.append({
            "title": title,
            "content": content
        })
        save_stories(stories)

        return redirect("/stories")

    return render_template("add_story.html")

if __name__ == "__main__":
    app.run(debug=True)