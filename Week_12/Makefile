build-no-cache:
	docker build -t grafana-image:latest .

run:
	docker run -d \
	--name my-grafana-container \
	-p 3000:3000 \
	--env-file .env \
	grafana-image:latest

stop:
	docker stop my-grafana-container

stop-and-remove:
	docker stop my-grafana-container && docker rm my-grafana-container

stop-and-rebuild:
	docker stop my-grafana-container && \
	docker rm my-grafana-container && \
	docker image rm grafana-image:latest
