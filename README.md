# AI Engineering Task

## Project Overview

This project is a simple AI text generation application using GPT-2 and FastAPI.

## AI Model Used

* GPT-2
* Hugging Face Transformers

## Technologies Used

* Python
* FastAPI
* Transformers
* Torch
* Uvicorn

## Installation Steps

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Mac/Linux

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Run AI Application

```bash
python app.py
```

## Run FastAPI Server

```bash
uvicorn main:app --reload
```

## API Endpoint

### Home Endpoint

```text
/
```

### Generate Endpoint

```text
/generate?prompt=hello
```

## Deployment

The project can be deployed using Render.

## Challenges Faced

* Virtual environment activation issue
* GPT-2 loading delay
* FastAPI configuration

## Future Improvements

* Better AI models
* Frontend UI
* Chat interface
* Database integration
* Authentication system
