from transformers import pipeline

summarizer = pipeline("summarization")

def summarize_text(transcript: str):
    summary = summarizer(transcript, max_length=150, min_length=50, do_sample=False)[0]['summary_text']
    
    action_items = [line for line in transcript.split('.') if "should" in line or "will" in line]
    
    return summary, action_items
