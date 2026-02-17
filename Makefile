build:
	docker compose build

run:
	docker compose up --no-recreate

buildrun: build run

clean:
	docker compose down --rmi local
