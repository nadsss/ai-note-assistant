# AI Note Assistant (Python CLI)

A beginner-friendly AI project you can publish on GitHub.

This app:
- Loads notes from a text file
- Splits them into chunks
- Uses TF-IDF + cosine similarity (classical NLP/AI)
- Answers questions by retrieving the most relevant chunk

## 1) Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## 2) Run

```bash
python app.py --notes sample_notes.txt
```

Then type your question, for example:
- "What is TinyML?"
- "Why is edge AI useful?"

Type `exit` to quit.

## 3) Files

- `app.py` - main AI retrieval CLI
- `sample_notes.txt` - sample knowledge base
- `requirements.txt` - dependencies
- `.gitignore` - ignores virtual env/cache

## 4) Publish to GitHub

After creating an empty GitHub repo, run:
```bash
cd C:\Users\Asus\projects\ai-note-assistant
git remote add origin https://github.com/<YOUR_USERNAME>/ai-note-assistant.git
git branch -M main
git push -u origin main
```
