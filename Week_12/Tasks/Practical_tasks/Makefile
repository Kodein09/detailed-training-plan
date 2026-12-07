IMAGE_NAME=ml-app
PORT=8000

build:
	docker build -t $(IMAGE_NAME) .

run:
	docker container run -d -p $(PORT):$(PORT) --name $(IMAGE_NAME)-container $(IMAGE_NAME)

stop:
	docker container stop $(IMAGE_NAME)-container || true
	docker container rm $(IMAGE_NAME)-container || true

rebuild: stop build run
