########## Stage 1: Build and run tests ##########
FROM python:3.10 AS builder

WORKDIR /
# create copy of src into /app to run
COPY service/ /service
COPY .env .env

# install app requirements
COPY pyproject.toml poetry.lock README.md pytest.ini /
RUN pip install --upgrade pip && \
    pip install poetry && \
    poetry install --no-root

# Run pytest for tests directory. If any of the Pytest tests fail,
# the command will exit with a non-zero exit code, signaling an error, and
# the Docker build process will stop at that point,
# preventing the creation of the final Docker image.
COPY tests/ /tests
RUN poetry run pytest -vv /tests 

# build FastAPI app, whch creates a /dist.
# As part of the build process, Poetry generates the distributable package
# (e.g., .whl or .tar.gz file) and places it in the dist directory of your project.
# If the dist directory does not exist, Poetry will create it automatically.
RUN poetry build

########## Stage 2: Production-ready image ##########
# create image for src only
FROM python:3.10-slim
WORKDIR /service
COPY --from=builder /dist/ /service/dist/
RUN pip install /service/dist/*.whl
# COPY requirements.txt /service
# RUN pip install --no-cache-dir -r requirements.txt

# run FastAPI app using gunicorn
ENV PORT=8080
CMD gunicorn service.app:app --workers 4 --worker-class uvicorn.workers.UvicornWorker

