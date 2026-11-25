# ML Model Deployment with FastAPI and Docker

A RandomForest classifier trained on the Iris dataset, served as a REST API with FastAPI and packaged in Docker.

## Project structure
```
ml-fastapi-docker/
├── main.py            # FastAPI app (GET /, POST /predict)
├── train.py           # trains the model and saves it
├── model.joblib       # saved trained model
├── requirements.txt   # Python dependencies
├── Dockerfile         # container instructions
├── screenshots/       # test results
└── README.md          # project description
```

## Run locally
```bash
pip install -r requirements.txt
python train.py                     
uvicorn main:app --reload --port 8000
```
- Root: http://localhost:8000/
- Swagger docs: http://localhost:8000/docs

## Example request
```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"sepal_length": 5.1, "sepal_width": 3.5, "petal_length": 1.4, "petal_width": 0.2}'
```
Response: `{"prediction": 0, "class_name": "setosa"}`

## Docker
```bash
docker build -t ml-fastapi-docker .
docker run -p 8000:8000 ml-fastapi-docker
```
Then open http://localhost:8000/docs and test `GET /` and `POST /predict` again.

## Screenshots

### Swagger docs page (local run)
![Swagger docs](screenshots/swagger-docs.png)

### GET / in Swagger (local run)
![Swagger root](screenshots/swagger-root.png)

### POST /predict in Swagger (local run)
![Swagger /predict](screenshots/swagger-predict.png)

### Docker build and run
![Docker build](screenshots/docker-build.png)

### Docker: Swagger docs page
![Docker Swagger docs](screenshots/docker-swagger-docs.png)

### Docker: GET /
![Docker GET /](screenshots/docker-swagger-root.png)

### Docker: POST /predict
![Docker POST /predict](screenshots/docker-swagger-predict.png)
