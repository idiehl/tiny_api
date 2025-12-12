# Tiny Text API 🧰

Tiny Text API is a small **FastAPI** microservice that exposes a few handy text utilities over HTTP.

Because sometimes you just want to turn “My First Blog Post!!!” into a clean slug and pretend you planned ahead.

---

## Features

- 🔗 **Slugify**
  - Convert any string into a URL-friendly slug.
- 📊 **Text Statistics**
  - Word count, character count, line count, average word length.
- 🧠 **Keyword Extraction**
  - Simple keyword frequency with stopword filtering and configurable limit.
- 📜 **Auto-docs**
  - Interactive Swagger UI at `/docs` and ReDoc at `/redoc`.

---

## Tech Stack

- **Python** (3.8+)
- **FastAPI**
- **Uvicorn**
- **Pydantic**

Very “I do backend now” with minimal effort.

---

## Installation

### 1. Clone the repo

```bash
git clone https://github.com/<your-username>/tiny-text-api.git
cd tiny-text-api
