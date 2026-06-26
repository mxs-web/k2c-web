.PHONY: dev up down logs build seed clean

dev:
	docker compose -f docker-compose.dev.yml up --build

up:
	docker compose up -d --build

down:
	docker compose down

logs:
	docker compose logs -f

build:
	docker compose build

seed:
	curl -X POST http://localhost/api/seed || curl -X POST http://localhost:8000/api/seed

clean:
	docker compose down -v
