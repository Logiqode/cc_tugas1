#!/bin/sh

# Clean up old container if it exists
docker rm -f calculator-app

docker container run \
	-dit \
	--name calculator-app \
	--volume $(pwd)/files:/app \
	--publish 8008:8008 \
	--workdir /app \
	python:3.13.0a1-alpine3.17 \
	python3 server.py