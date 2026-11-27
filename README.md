# ML Model Deployment with FastAPI and Docker

A RandomForest classifier trained on the Iris dataset, served as a REST API with FastAPI and packaged in Docker.

## Project structure
```
ml-fastapi-docker/
├── main.py            # FastAPI app (GET /, POST /predict)
├── app.py             # Streamlit frontend (SIS 3)
├── train.py           # trains the model, logs to MLflow, saves model.joblib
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
Note: since SIS 3, `train.py` also logs to MLflow, so run `pip install mlflow` before `python train.py`.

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

## Screenshots - Practical Task 6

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

---

# SIS 3: MLflow and Streamlit

SIS 3 continues Practical Task 6. The screenshots below belong to SIS 3.

What was added:
- `train.py` now logs the training to MLflow: experiment `iris-classification`, parameters (`n_estimators`, `max_depth`), metrics (`accuracy`, `f1_score`) and the model artifact. The model is registered in the MLflow Model Registry as `iriska-random-forest`.
- `app.py` is a simple Streamlit frontend. It sends the entered measurements to the FastAPI `/predict` endpoint and shows the predicted class.

## Run SIS 3
```bash
pip install mlflow streamlit requests

# 1. train, log to MLflow and register the model
python train.py

# 2. open MLflow UI: http://127.0.0.1:5000
mlflow ui --backend-store-uri sqlite:///mlflow.db

# 3. start the API
uvicorn main:app --port 8000

# 4. start the frontend (in another terminal): http://localhost:8501
streamlit run app.py
```

## Screenshots - SIS 3

### MLflow: runs
![MLflow runs](screenshots/mlflow-runs.png)

### MLflow: run parameters and metrics
![MLflow run overview](screenshots/mlflow-run-overview.png)

### MLflow: model artifacts
![MLflow artifacts](screenshots/mlflow-artifacts.png)

### MLflow: logged model
![MLflow models](screenshots/mlflow-models.png)

### MLflow: Model Registry (name and version)
![MLflow registry](screenshots/mlflow-registry.png)

### Streamlit frontend
![Streamlit prediction](screenshots/streamlit-predict.png)
