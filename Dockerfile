FROM docker.io/library/python:3.12-slim
WORKDIR /app
COPY calculator.py
COPY batch_calculator.py
CMD ["python", "batch_calculator.py"]
