.PHONY: build run all clean

all: build run

build:
	docker build -t john-ctf .

run:
	docker run -it john-ctf

clean:
	docker rm -f $$(docker ps -aq --filter ancestor=john-ctf) 2>/dev/null || true
	docker rmi -f john-ctf