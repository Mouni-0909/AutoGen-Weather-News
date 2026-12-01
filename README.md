# AutoGen Weather News Agent

## Overview
An AI-powered weather news agent built using AutoGen and Python. It retrieves recent weather news for a user-specified city and summarizes the information in three short bullet points.

## Features
- City-based weather news search
- Automatic AI tool calling
- Keyless web search using DDGS
- Concise three-line response
- Error handling and hallucination prevention instructions
- Secure API key configuration

## Technologies Used
- Python
- AutoGen
- OpenAI GPT-4.1-mini
- DDGS
- Python-dotenv

## Workflow
User Input → AutoGen Agent → DDGS Search → Tool Reflection → Weather News Summary

## Installation

```bash
pip install -r requirements.txt
```
```

## Execution

```bash
python weather_news.py
```

Enter a city name to retrieve recent weather news.

## Known Limitations
Search results depend on backend availability, location coverage and news freshness. Further improvements to search reliability are planned.

## Learning Outcomes
- AutoGen tool integration
- AI agent function calling
- Web search integration
- Tool reflection and response generation
- Error handling and debugging
