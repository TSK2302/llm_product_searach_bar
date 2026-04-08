dataset https://www.kaggle.com/datasets/vikashrajluhaniwal/fashion-images

python -m uvicorn app.main:app --reload

or 

docker-compose build
docker-compose up -d qdrant
docker-compose run embed
docker-compose up api

after uncommenting and re commenting  offline/docker