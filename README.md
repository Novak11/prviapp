# Simple Python Web Application

A basic Flask web application with multiple API endpoints and a friendly web interface.

## Features

- **Web Interface**: Clean, responsive home page listing all available endpoints
- **RESTful API**: JSON endpoints for various operations
- **Health Monitoring**: Built-in health check endpoint
- **Docker Support**: Containerized for easy deployment

## Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Home page with app information |
| `/api/hello` | GET | Returns a JSON greeting message |
| `/api/time` | GET | Returns current server time in multiple formats |
| `/api/status` | GET | Returns application status and version info |
| `/health` | GET | Health check endpoint |

## Running Locally

### Prerequisites
- Python 3.11 or higher
- pip

### Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Open your browser and navigate to:
```
http://localhost:8080
```

## Running with Docker

### Build the Docker image:
```bash
docker build -t simple-python-app .
```

### Run the container:
```bash
docker run -p 8080:8080 simple-python-app
```

### Access the application:
```
http://localhost:8080
```

## Example API Responses

### GET /api/hello
```json
{
  "message": "Hello from Python!",
  "status": "success",
  "timestamp": "2025-11-06T15:30:00.000000"
}
```

### GET /api/time
```json
{
  "current_time": "2025-11-06T15:30:00.000000",
  "unix_timestamp": 1730908200.0,
  "formatted": "2025-11-06 15:30:00"
}
```

### GET /api/status
```json
{
  "status": "running",
  "app_name": "Simple Python App",
  "version": "1.0.0",
  "uptime": "online"
}
```

## Project Structure

```
.
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── Dockerfile         # Docker configuration
└── README.md          # This file
```

## Technologies Used

- **Flask 3.0.0**: Web framework
- **Python 3.11**: Programming language
- **Docker**: Containerization

## License

This is a simple example application for demonstration purposes.
