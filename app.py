from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import torch
from transformers import BertForSequenceClassification, BertTokenizer
import logging
from typing import Dict, Any
import os
import random

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(title="Sentiment Analysis API", version="1.0.0")

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Initialize templates
templates = Jinja2Templates(directory="templates")

# Global variables for model and tokenizer
model = None
tokenizer = None

# Label mapping for sentiment categories
LABEL_MAPPING = {
    0: "Irrelevant",
    1: "Negative", 
    2: "Neutral",
    3: "Positive"
}

# Color mapping for sentiment display
COLOR_MAPPING = {
    "Positive": "bg-green-100 text-green-800 border-green-200",
    "Negative": "bg-red-100 text-red-800 border-red-200", 
    "Neutral": "bg-blue-100 text-blue-800 border-blue-200",
    "Irrelevant": "bg-gray-100 text-gray-800 border-gray-200"
}

# Emoji mapping for sentiment display
EMOJI_MAPPING = {
    "Positive": "🟢",
    "Negative": "🔴",
    "Neutral": "🔵", 
    "Irrelevant": "⚪"
}

# Random Instagram comments with varying sentiments
RANDOM_COMMENTS = {
    "Positive": [
        "This is absolutely amazing! 🔥",
        "Love this so much! 💕",
        "You're so talented! Keep it up! ✨",
        "This made my day! 😍",
        "Incredible work! You're inspiring! 🌟",
        "So beautiful! Can't stop looking at this! 👏",
        "This is exactly what I needed to see today! 💯",
        "You're killing it! 🔥🔥🔥",
        "This is pure art! 🎨",
        "Absolutely stunning! No words! 😱",
        "You're so creative! Love your style! 💖",
        "This is goals! 🎯",
        "So inspiring! Thank you for sharing! 🙏",
        "This is everything! 💫",
        "You're amazing! Keep shining! ✨",
        "This is so wholesome! 🥺",
        "Perfect! Just perfect! 👌",
        "This gives me life! 🌈",
        "You're so talented! Wow! 🤩",
        "This is the content I'm here for! 🎉"
    ],
    "Negative": [
        "This is terrible, honestly 😒",
        "Not impressed at all...",
        "This is so overrated 🙄",
        "Why is this even a thing?",
        "This is just bad, sorry not sorry",
        "Waste of time watching this",
        "This is so cringe 😬",
        "Not my cup of tea at all",
        "This is disappointing",
        "Why would anyone like this?",
        "This is so fake",
        "Not worth the hype",
        "This is just noise",
        "So over this trend",
        "This is problematic",
        "Not feeling this at all",
        "This is so basic",
        "Why is this popular?",
        "This is just not it",
        "So underwhelming"
    ],
    "Neutral": [
        "Interesting perspective 🤔",
        "I see what you mean",
        "That's one way to look at it",
        "Fair point",
        "I can see both sides",
        "That's a valid opinion",
        "I understand where you're coming from",
        "That's one interpretation",
        "I see the logic there",
        "That makes sense",
        "I can see that",
        "That's reasonable",
        "I get what you're saying",
        "That's a way to think about it",
        "I see the point",
        "That's one take on it",
        "I can see the reasoning",
        "That's a perspective",
        "I understand the thought process",
        "That's one way to see it"
    ]
}

def load_model():
    """Load the BERT model and tokenizer from local directory"""
    global model, tokenizer
    
    try:
        model_path = "./bert_sentiment_model"
        
        # Check if model directory exists
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model directory not found: {model_path}")
        
        logger.info(f"Loading model from {model_path}")
        
        # Load tokenizer
        tokenizer = BertTokenizer.from_pretrained(model_path)
        
        # Load model
        model = BertForSequenceClassification.from_pretrained(model_path)
        
        # Set model to evaluation mode
        model.eval()
        
        # Move to GPU if available
        device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        model.to(device)
        
        logger.info(f"Model loaded successfully on {device}")
        
    except Exception as e:
        logger.error(f"Error loading model: {str(e)}")
        raise e

def predict_sentiment(text: str) -> Dict[str, Any]:
    """Predict sentiment for the given text"""
    global model, tokenizer
    
    if model is None or tokenizer is None:
        raise RuntimeError("Model not loaded")
    
    try:
        # Tokenize input text
        inputs = tokenizer(
            text,
            return_tensors="pt",
            truncation=True,
            padding=True,
            max_length=512
        )
        
        # Move inputs to same device as model
        device = next(model.parameters()).device
        inputs = {k: v.to(device) for k, v in inputs.items()}
        
        # Get prediction
        with torch.no_grad():
            outputs = model(**inputs)
            predictions = torch.nn.functional.softmax(outputs.logits, dim=-1)
            predicted_class = torch.argmax(predictions, dim=-1).item()
            confidence = predictions[0][predicted_class].item()
        
        # Map to sentiment label
        sentiment = LABEL_MAPPING.get(predicted_class, "Unknown")
        
        return {
            "sentiment": sentiment,
            "confidence": round(confidence * 100, 2),
            "predicted_class": predicted_class
        }
        
    except Exception as e:
        logger.error(f"Error during prediction: {str(e)}")
        raise e

@app.on_event("startup")
async def startup_event():
    """Load model on startup"""
    load_model()

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    """Serve the main page"""
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/predict")
async def predict(request: Request, text: str = Form(...)):
    """API endpoint for sentiment prediction"""
    try:
        if not text.strip():
            return {
                "error": "Please provide some text to analyze",
                "sentiment": None,
                "confidence": None
            }
        
        result = predict_sentiment(text)
        
        return {
            "sentiment": result["sentiment"],
            "confidence": result["confidence"],
            "predicted_class": result["predicted_class"],
            "text": text
        }
        
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        return {
            "error": f"Error during prediction: {str(e)}",
            "sentiment": None,
            "confidence": None
        }

@app.get("/random-comment")
async def get_random_comment():
    """Get a random Instagram comment"""
    try:
        # Flatten all comments into a single list
        all_comments = []
        for sentiment_comments in RANDOM_COMMENTS.values():
            all_comments.extend(sentiment_comments)
        
        # Choose a random comment from all comments
        comment = random.choice(all_comments)
        
        return {
            "comment": comment
        }
        
    except Exception as e:
        logger.error(f"Error getting random comment: {str(e)}")
        return {
            "error": f"Error getting random comment: {str(e)}",
            "comment": None
        }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "model_loaded": model is not None,
        "tokenizer_loaded": tokenizer is not None
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)