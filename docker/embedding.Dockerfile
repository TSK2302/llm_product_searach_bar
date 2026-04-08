# docker/embed.Dockerfile

FROM python:3.10

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir -r requirements.txt
RUN pip install -e .

CMD ["python", "-m", "scripts.index_data"]