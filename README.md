# FastAPI Web Page Summarizer 🚀

A high-performance web application that intelligently summarizes web pages using OpenAI's GPT models. Built with FastAPI for speed and scalability.

## 📋 Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [API Documentation](#api-documentation)
- [Testing](#testing)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [Troubleshooting](#troubleshooting)
- [License](#license)

## 🎯 Overview

The FastAPI Web Page Summarizer extracts content from any web page and generates concise, intelligent summaries using OpenAI's language models. Perfect for quickly understanding long articles, blog posts, or documentation without reading the entire content.

## ✨ Features

- **Fast Performance**: Built with FastAPI for high-speed async operations
- **Smart Content Extraction**: Intelligently extracts main content while filtering out navigation, ads, and boilerplate
- **AI-Powered Summaries**: Uses OpenAI GPT models for high-quality summarization
- **Customizable Length**: Control summary length based on your needs
- **Security First**: API keys managed through environment variables
- **Interactive Docs**: Auto-generated API documentation with Swagger UI
- **Error Handling**: Comprehensive error handling for various edge cases

## 🔧 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.11+** (recommended)
- **Anaconda** (for environment management)
- **OpenAI API Key** ([Get one here](https://platform.openai.com/api-keys))
- **Git** (for version control)

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/Aditya-kr-jha/web_summarizer.git
cd AI_Summarizer
```

### 2. Set Up Conda Environment
```bash
# Create a new conda environment
conda create -n fastapi-summarizer python=3.11 -y

# Activate the environment
conda activate fastapi-summarizer
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```


## ⚙️ Configuration

### 1. Environment Variables
Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

**Important**: Never commit your `.env` file to version control!

### 2. Verify OpenAI API Key
Ensure your OpenAI API key has sufficient credits and access to GPT models.

## 🎮 Usage

### Starting the Server
```bash
# Start the development server
uvicorn main:app --reload

# Or for production
uvicorn main:app --host 0.0.0.0 --port 8000
```

The server will start at `http://localhost:8000`

### Interactive API Documentation
Visit `http://localhost:8000/docs` for the interactive Swagger UI documentation.

### Alternative Documentation
Visit `http://localhost:8000/redoc` for ReDoc-style documentation.

## 📚 API Documentation

### Base URL
```
http://localhost:8000
```

### Endpoints

#### 🏠 Health Check
```http
GET /
```

**Response:**
```json
{
  "message": "Welcome to Web Page Summarizer API"
}
```

#### 📝 Summarize Web Page
```http
POST /summarize
```

**Request Body:**
```json
{
  "url": "https://example.com/article",
  "max_length": 150
}
```

**Parameters:**
- `url` (required): Valid HTTP/HTTPS URL to summarize
- `max_length` (optional): Maximum summary length in words (default: 150)

**Response:**
```json
{
  "url": "https://example.com/article",
  "title": "Article Title",
  "summary": "AI-generated summary of the article content...",
  "word_count": 142
}
```

**Error Responses:**
```json
{
  "detail": "Error message describing what went wrong"
}
```

### Status Codes
- `200`: Success
- `400`: Bad Request (invalid URL, no content found)
- `500`: Internal Server Error (API issues, network problems)

## 🧪 Testing

### Run Test Script
```bash
python test_api.py
```

### Manual Testing with cURL
```bash
# Test the health endpoint
curl http://localhost:8000/

# Test summarization
curl -X POST "http://localhost:8000/summarize" \
     -H "Content-Type: application/json" \
     -d '{"url": "https://en.wikipedia.org/wiki/Artificial_intelligence", "max_length": 100}'
```

### Testing with Python Requests
```python
import requests

response = requests.post(
    "http://localhost:8000/summarize",
    json={
        "url": "https://example.com",
        "max_length": 150
    }
)

print(response.json())
```

## 📁 Project Structure

```
fastapi-summarizer/
├── main.py                 # Main FastAPI application
├── requirements.txt        # Python dependencies
├── setup.sh               # Environment setup script
├── test_api.py            # API testing script
├── .env                   # Environment variables (create this)
├── .gitignore            # Git ignore rules
├── README.md             # This file
└── __pycache__/          # Python cache (auto-generated)
```

## 🤝 Contributing

We welcome contributions! Here's how to get started:

### 1. Fork the Repository
Click the "Fork" button on GitHub.

### 2. Create a Feature Branch
```bash
git checkout -b feature/your-feature-name
```

### 3. Make Your Changes
- Follow Python PEP 8 style guidelines
- Add docstrings to new functions
- Update tests if necessary

### 4. Commit Your Changes
```bash
git commit -m "Add: Your descriptive commit message"
```

### 5. Push and Create PR
```bash
git push origin feature/your-feature-name
```

Then create a Pull Request on GitHub.

### Development Guidelines
- Write clear, self-documenting code
- Add appropriate error handling
- Include type hints where possible
- Test your changes thoroughly

## 🐛 Troubleshooting

### Common Issues

#### 1. OpenAI API Key Not Found
```
ValueError: OPENAI_API_KEY environment variable is required
```
**Solution**: Ensure your `.env` file exists and contains a valid OpenAI API key.

#### 2. Module Not Found Errors
```
ModuleNotFoundError: No module named 'fastapi'
```
**Solution**: Activate your conda environment and install dependencies:
```bash
conda activate fastapi-summarizer
pip install -r requirements.txt
```

#### 3. URL Fetch Errors
```
Failed to fetch webpage: Connection timeout
```
**Solution**: Check your internet connection and ensure the URL is accessible.

#### 4. OpenAI API Rate Limits
```
Failed to generate summary: Rate limit exceeded
```
**Solution**: Wait a moment and try again, or check your OpenAI usage limits.


## 📈 Performance Tips

- Use appropriate `max_length` values to balance quality and API costs
- Consider implementing caching for frequently accessed URLs
- Monitor your OpenAI API usage to avoid unexpected charges

## 🔮 Future Enhancements

- [ ] Add support for PDF documents
- [ ] Implement caching for repeated URLs
- [ ] Add batch processing capabilities
- [ ] Support for multiple summary formats
- [ ] Integration with other LLM providers
- [ ] Rate limiting and user authentication

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Aditya Kumar Jha**
- GitHub: [@Aditya-kr-jha](https://github.com/Aditya-kr-jha)
- Portfolio: [https://studio--jhapy-8oigf.us-central1.hosted.app]

## 🙏 Acknowledgments

- [FastAPI](https://fastapi.tiangolo.com/) for the amazing web framework
- [OpenAI](https://openai.com/) for powerful language models
- [Beautiful Soup](https://www.crummy.com/software/BeautifulSoup/) for HTML parsing
- [HTTPX](https://www.python-httpx.org/) for async HTTP client

---

⭐ **Star this repository if you find it helpful!**

Made with ❤️ by [Aditya Kumar Jha](https://github.com/Aditya-kr-jha)
