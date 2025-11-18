# src/summarize.py

from transformers import pipeline

# Load summarization model
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def summarize_text(text):
    # Truncate text to 1024 tokens (BART max)
    # Using simple heuristic: max 1000 words
    max_words = 1000
    words = text.split()
    if len(words) > max_words:
        text = " ".join(words[:max_words])

    try:
        result = summarizer(
            text,
            max_length=130, 
            min_length=30, 
            do_sample=False
        )
        return result[0]["summary_text"]
    except Exception as e:
        return f"Error in summarization: {str(e)}"
