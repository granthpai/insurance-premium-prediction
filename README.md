# Insurance Premium Prediction API

A FastAPI-based web service for predicting insurance premiums based on various customer attributes. This project provides a machine learning model wrapped in a REST API that can be easily deployed and integrated with other applications.

## Features

- Predict insurance premiums using a pre-trained machine learning model
- RESTful API endpoints for easy integration
- Input validation using Pydantic models
- Containerized with Docker for easy deployment
- Environment configuration support

## Project Structure

```
insurance_prem_prediction/
├── app.py                 # Main FastAPI application
├── requirements.txt       # Python dependencies
├── Dockerfile             # Docker configuration
├── model/
│   ├── model.pkl         # Pre-trained model
│   └── predict.py        # Prediction logic
├── schema/
│   ├── user_input.py     # Input data models
│   └── prediction_response.py  # Response models
└── config/
    └── city_tier.py      # City tier configuration
```

## Prerequisites

- Python 3.8+
- pip (Python package manager)
- Docker (optional, for containerized deployment)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd insurance_prem_prediction
   ```

2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the API Locally

1. Start the FastAPI server:
   ```bash
   uvicorn app:app --reload
   ```

2. The API will be available at `http://localhost:8000`

### API Endpoints

- `GET /`: Health check endpoint
- `POST /predict`: Predict insurance premium

### Example Request

```bash
curl -X 'POST' \
  'http://localhost:8000/predict' \
  -H 'Content-Type: application/json' \
  -d '{
    "age": 25,
    "sex": "male",
    "bmi": 28.5,
    "children": 0,
    "smoker": false,
    "city_tier": 1
  }'
```

### Example Response

```json
{
  "predicted_premium": 5000.75,
  "confidence": 0.95
}
```

## Docker Deployment

1. Build the Docker image:
   ```bash
   docker build -t insurance-premium-predictor .
   ```

2. Run the container:
   ```bash
   docker run -d -p 8000:80 insurance-premium-predictor
   ```

## Environment Variables

- `PORT`: Port to run the application on (default: 80 in Docker, 8000 locally)
- `DEBUG`: Set to `True` for development (default: `False`)

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- FastAPI for the awesome web framework
- Scikit-learn for the machine learning capabilities
- Uvicorn for the ASGI server
