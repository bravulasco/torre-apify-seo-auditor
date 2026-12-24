FROM apify/actor-python:3.12
COPY . ./
CMD ["python3", "-m", "unittest", "discover", "-s", "tests"]
