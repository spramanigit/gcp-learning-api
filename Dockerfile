FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml .
COPY app ./app

RUN pip install --no-cache-dir build
RUN python -m build --wheel
RUN pip install --no-cache-dir dist/*.whl

CMD ["python", "-m", "app.main"]
