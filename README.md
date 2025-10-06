# 🤖 Sentiment Analysis Web App

A professional FastAPI web application for sentiment analysis using BERT model with a modern, responsive UI built with TailwindCSS.

## ✨ Features

- **AI-Powered Analysis**: Uses fine-tuned BERT model for accurate sentiment detection
- **Modern UI/UX**: Beautiful gradient design with glass-morphism effects
- **Real-time Results**: Instant sentiment analysis with confidence scores
- **Responsive Design**: Works perfectly on desktop, tablet, and mobile devices
- **4 Sentiment Categories**: Positive, Negative, Neutral, and Irrelevant
- **Visual Feedback**: Color-coded results with emojis and animated progress bars
- **Smooth Animations**: Engaging user experience with CSS transitions

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone or download the project**
   ```bash
   git clone https://github.com/yourusername/Sentiment-Analysis.git
   cd Sentiment-Analysis
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Download the BERT model** (Required - 437MB)
   
   **📥 Download from Google Drive:**
   [Download Model Files](https://drive.google.com/drive/folders/1x6U2OcmFU1PT3lK0VsnVO2rEAG5D6AGM?usp=sharing)
   
   **📋 Setup Instructions:**
   1. Click the link above to open Google Drive
   2. Download all 6 model files individually, or select all and download as a zip
   3. Create a `bert_sentiment_model/` folder in your project root
   4. Place all downloaded files in the `bert_sentiment_model/` folder

4. **Run the application**
   ```bash
   uvicorn app:app --reload
   ```

5. **Open your browser**
   ```
   http://127.0.0.1:8000
   ```

## 📥 Model Download Instructions

The BERT model files are **not included** in this repository due to their large size (437MB). You need to download them separately:

### 🤖 Required Model Files
```
bert_sentiment_model/
├── config.json              # Model configuration
├── model.safetensors        # Model weights (437MB) ⚠️
├── special_tokens_map.json  # Special token mappings
├── tokenizer_config.json    # Tokenizer configuration
├── training_args.bin        # Training arguments
└── vocab.txt               # Vocabulary file
```

### 📋 Download Steps

1. **Click the download link** in the installation section above
2. **Download the zip file** to your computer
3. **Extract the zip file** to your project root directory
4. **Verify the folder structure** looks like this:
   ```
   Sentiment-Analysis/
   ├── app.py
   ├── bert_sentiment_model/  ← Extract here
   │   ├── config.json
   │   ├── model.safetensors
   │   ├── special_tokens_map.json
   │   ├── tokenizer_config.json
   │   ├── training_args.bin
   │   └── vocab.txt
   └── ...
   ```

5. **Test the installation** by running the app - it should load without errors

## 📁 Project Structure

```
Sentiment-Analysis/
├── app.py                      # FastAPI backend application
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── templates/
│   └── index.html             # Main web interface
├── static/
│   └── style.css              # Additional CSS styles
└── bert_sentiment_model/      # Pre-trained BERT model files
    ├── config.json
    ├── model.safetensors
    ├── tokenizer_config.json
    └── ... (other model files)
```

## 🎯 Usage

1. **Enter Text**: Type or paste any text in the textarea
2. **Analyze**: Click the "🔍 Analyze Sentiment" button
3. **View Results**: See the sentiment prediction with confidence score
4. **Try Again**: Click "← Analyze another text" to analyze more content

## 🎨 Sentiment Categories

| Sentiment | Emoji | Color | Description |
|-----------|-------|-------|-------------|
| **Positive** | 🟢 | Green | Happy, optimistic, favorable content |
| **Negative** | 🔴 | Red | Sad, angry, unfavorable content |
| **Neutral** | 🔵 | Blue | Objective, factual, balanced content |
| **Irrelevant** | ⚪ | Gray | Off-topic or unclear content |

## 🔧 API Endpoints

### Web Interface
- `GET /` - Main web application interface

### API Endpoints
- `POST /predict` - Analyze text sentiment
  ```json
  {
    "text": "I love this product!"
  }
  ```
- `GET /health` - Health check endpoint

## 🛠️ Technical Details

- **Backend**: FastAPI with Python
- **Frontend**: HTML5, TailwindCSS, Vanilla JavaScript
- **ML Model**: BERT (Bidirectional Encoder Representations from Transformers)
- **Server**: Uvicorn ASGI server
- **Styling**: Modern CSS with glass-morphism and gradient effects

## 🎭 Customization

### Changing Model Labels
Edit the `LABEL_MAPPING` in `app.py` to customize sentiment categories:

```python
LABEL_MAPPING = {
    0: "Your_Label_1",
    1: "Your_Label_2", 
    2: "Your_Label_3",
    3: "Your_Label_4"
}
```

### Styling Customization
- Modify `templates/index.html` for layout changes
- Edit `static/style.css` for additional styles
- Update TailwindCSS classes for design tweaks

## 🔍 Troubleshooting

### Common Issues

1. **Model Loading Error**
   - Ensure `bert_sentiment_model/` directory exists
   - Check that all model files are present
   - Verify sufficient system memory (BERT models require ~1GB RAM)

2. **Port Already in Use**
   ```bash
   uvicorn app:app --reload --port 8001
   ```

3. **Dependencies Issues**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt --force-reinstall
   ```

## 📊 Performance

- **Model Loading**: ~5-10 seconds on first startup
- **Prediction Speed**: ~100-500ms per text analysis
- **Memory Usage**: ~1-2GB RAM for model + application
- **Supported Text Length**: Up to 512 tokens (BERT limit)

## 🤝 Contributing

Feel free to submit issues, feature requests, or pull requests to improve this application!

## 📄 License

This project is open source and available under the MIT License.

---

**Built with ❤️ using FastAPI, BERT, and TailwindCSS**