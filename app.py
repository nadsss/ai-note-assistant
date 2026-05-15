import argparse
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def chunk_text(text: str, chunk_size: int = 400):
    text = " \".join(text.split())
    return [text[i:i+chunk_size] for i in range(0, len(text), chunk_size) if text[i:i+chunk_size].strip()]


def build_index(chunks):
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(chunks)
    return vectorizer, matrix


def answer_question(question, chunks, vectorizer, matrix):
    q_vec = vectorizer.transform([question])
    sims = cosine_similarity(q_vec, matrix).flatten()
    best_idx = sims.argmax()
    best_score = float(sims[best_idx])

    if best_score < 0.08:
        return "I couldn't find a confident answer in your notes.", best_score

    return chunks[best_idx], best_score


def main():
    parser = argparse.ArgumentParser(description="AI Note Assistant (TF-IDF retrieval)")
    parser.add_argument("--notes", type=str, default="sample_notes.txt", help="Path to notes text file")
    args = parser.parse_args()

    notes_path = Path(args.notes)
    if not notes_path.exists():
        print(f"Notes file not found: {notes_path}")
        return

    text = notes_path.read_text(encoding="utf-8")
    chunks = chunk_text(text)
    if not chunks:
        print("No usable text found in notes file.")
        return

    vectorizer, matrix = build_index(chunks)

    print("AI Note Assistant is ready! Ask a question (or type 'exit').\n")
    while True:
        q = input("You: ').strip()
        if q.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break

        ans, score = answer_question(q, chunks, vectorizer, matrix)
        print(f"Assistant (score={score:.3f}): {ans}\n")


if __name__ == "__main__":
    main()
