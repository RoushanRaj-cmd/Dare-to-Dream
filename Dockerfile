FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml requirements.txt README.md ./
RUN pip install --no-cache-dir -r requirements.txt

COPY src ./src
RUN pip install --no-cache-dir --no-deps -e .

ENTRYPOINT ["eccrs-sim"]
