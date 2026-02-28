from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class CommentRequest(BaseModel):
    comment: str

class CommentResponse(BaseModel):
    sentiment: str
    rating: int


# Simple sentiment word lists
positive_words = ["good", "great", "excellent", "amazing", "love", "awesome", "best", "fantastic"]
negative_words = ["bad", "worst", "terrible", "hate", "awful", "poor", "disappointing"]


def analyze_sentiment(comment: str):

    text = comment.lower()

    pos_count = sum(word in text for word in positive_words)
    neg_count = sum(word in text for word in negative_words)

    if pos_count > neg_count:
        sentiment = "positive"
        rating = min(5, 3 + pos_count)
    elif neg_count > pos_count:
        sentiment = "negative"
        rating = max(1, 3 - neg_count)
    else:
        sentiment = "neutral"
        rating = 3

    return sentiment, rating


@app.post("/comment", response_model=CommentResponse)
async def analyze_comment(request: CommentRequest):

    if not request.comment.strip():
        raise HTTPException(status_code=400, detail="Comment cannot be empty")

    sentiment, rating = analyze_sentiment(request.comment)

    return {
        "sentiment": sentiment,
        "rating": rating
    }