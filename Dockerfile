FROM python:3.12-slim

# .pyc yazma
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
# (opsiyonel) yine de bytecode istersem tek klasörde toplansın
# ENV PYTHONPYCACHEPREFIX=/app/.pycache

WORKDIR /app
COPY pyproject.toml ./
RUN pip install -e .

COPY src ./src
COPY data ./data

CMD ["python", "-m", "src.main"]