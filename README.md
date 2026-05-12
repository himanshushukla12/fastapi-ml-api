# FastAPI ML API

A simple machine learning API built with FastAPI.

## Features

- **RESTful API** - Built with FastAPI
- **ML Predictions** - Simple prediction endpoint
- **Health Check** - Service health monitoring
- **Type Safety** - Pydantic models for request/response validation
- **Comprehensive Tests** - Unit tests with pytest

## Installation

1. Clone the repository:
```bash
cd fastapi-ml-api
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the API

Start the server:
```bash
python main.py
```

The API will be available at `http://localhost:8000`

Access the interactive API documentation at `http://localhost:8000/docs`

## API Endpoints

### GET `/`
Root endpoint
- **Response**: Welcome message

### GET `/health`
Health check
- **Response**: Service health status

### POST `/predict`
Make predictions
- **Request Body**:
  ```json
  {
    "features": [1.0, 2.0, 3.0]
  }
  ```
- **Response**:
  ```json
  {
    "prediction": 2.0,
    "confidence": 0.95
  }
  ```

## Running Tests

Run the test suite:
```bash
pytest test_main.py -v
```

Run with coverage:
```bash
pytest test_main.py --cov=main
```

## Project Structure

```
fastapi-ml-api/
├── main.py           # FastAPI application
├── requirements.txt  # Python dependencies
├── test_main.py      # Unit tests
└── README.md         # This file
```

## Dependencies

- **fastapi** - Web framework
- **uvicorn** - ASGI server
- **pydantic** - Data validation
- **numpy** - Numerical computing
- **pytest** - Testing framework

## License

MIT
