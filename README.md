# AI Phishing Detection Tool

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)
![Groq](https://img.shields.io/badge/LLM-Groq-orange)

An AI-powered cybersecurity tool that analyzes emails and messages to detect potential phishing attacks using large language models (LLMs).

## Features

- Phishing detection using AI analysis
- Detection of suspicious URLs
- Identification of social engineering indicators
- Confidence scoring for phishing likelihood
- Clear explanation of detected phishing indicators
- User-friendly web interface built with Streamlit

## How It Works

The system analyzes text messages or emails and evaluates them based on common phishing indicators such as:

- Suspicious or mismatched URLs
- Urgent or threatening language
- Impersonation attempts
- Requests for sensitive information
- Generic or non-personalized messages

The AI then returns:

- Verdict (Phishing / Suspicious / Legitimate)
- Confidence Score
- Reasoning behind the decision
- Recommended action

## Tech Stack

- Python
- Streamlit
- Groq API 
- Python-dotenv

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/AI-Phishing-Detection.git
cd AI-Phishing-Detection
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your API key:

```
OPENAI_API_KEY=your_api_key_here
```

## Running the Application

Start the Streamlit app:

```bash
streamlit run app.py
```

The application will open in your browser at:

```
http://localhost:8501
```

## Example

Input message:

```
Click here immediately to verify:
http://secure-bank-login.xyz
```

Output:

```
Verdict: Phishing
Confidence Score: 95%

Reason:
- Suspicious URL
- Urgent language
- Possible impersonation attempt

Recommendation:
Do not click the link and verify the message through the official website.
```

## Security Disclaimer

This tool is intended for educational and cybersecurity awareness purposes. It should not be used as the sole mechanism for phishing detection in production environments.

## Author

Cybersecurity student focused on Blue Team.

## License

MIT License