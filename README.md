# LLM Book Recommendation API

A **FastAPI-based Book Recommendation API** that uses OpenAI GPT models to provide personalized book recommendations based on a user's profile, interests, favorite genres, and reading history.

---

## Table of Contents

- [Features](#features)  
- [Tech Stack](#tech-stack)  
- [Installation](#installation)  
- [Environment Variables](#environment-variables)  
- [Running the API](#running-the-api)  
- [API Endpoints](#api-endpoints)  
  - [Root Endpoint](#root-endpoint)  
  - [Recommend Endpoint](#recommend-endpoint)  
- [Request & Response Examples](#request--response-examples)  

---

## Features

- Personalized book recommendations using LLM (OpenAI GPT models)  
- Supports user profile including:
  - Name & age  
  - Favorite genres  
  - Interests  
  - Reading history  
- Optional catalog support (recommend from a specific set of books)  
- Strict JSON output for easy integration with frontend apps  
- FastAPI backend with Swagger UI for testing  

---

## Tech Stack

- **Python 3.11+**  
- **FastAPI** → API framework  
- **Pydantic** → Data validation & request/response schema  
- **OpenAI GPT** → LLM for book recommendations  
- **Dotenv** → Load API key from `.env` file  

---

### Install dependencies:

pip install fastapi uvicorn python-dotenv openai

---


### Environment Variables
Create a .env file in the project root and add your OpenAI API key:

OPENAI_API_KEY=sk-your_openai_api_key_here
Note: Never commit your API key to a public repository.

---


### Running the API 
Start the FastAPI server: uvicorn main:app --reload
API will be available at http://127.0.0.1:8000

### Swagger UI (API documentation & testing) available at http://127.0.0.1:8000/docs

---

### API Endpoints
Root Endpoint
GET /

#### Response:

json
Copy code
{
  "status": "API running successfully!"
}

---

### Recommend Endpoint
POST /recommend

Generate personalized book recommendations using LLM.

#### Request Body Schema:

json
{
  "model": "gpt-5-mini",
  "user_profile": {
    "name": "Ali",
    "age": 24,
    "favorite_genres": ["history", "mystery"],
    "interests": "crime solving, world wars"
  },
  "catalog": [
    {
      "title": "The Da Vinci Code",
      "author": "Dan Brown",
      "genre": "Mystery"
    }
  ],
  "k": 3
}
model → OpenAI GPT model name (e.g., "gpt-5-mini")

user_profile → User information

catalog → Optional list of books to recommend from

k → Number of recommendations (1–20)

#### Response Example:

json
Copy code
{
  "model_used": "gpt-5-mini",
  "result": {
    "recommendations": [
      {
        "title": "The Da Vinci Code",
        "author": "Dan Brown",
        "genre": "Mystery",
        "reason": "A thrilling crime-mystery tied with historical secrets.",
        "source": "external"
      },
      {
        "title": "Sherlock Holmes",
        "author": "Arthur Conan Doyle",
        "genre": "Mystery",
        "reason": "Classic detective stories matching user's interest in crime solving.",
        "source": "external"
      }
    ]
  }
}
