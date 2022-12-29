# python 3.10 base image
FROM python:3.10

# create copy of src into /app to run
COPY src/ /app
WORKDIR /app

# install app requirements
COPY requirements.txt /app
RUN apt-get update && \
    pip install --upgrade pip && pip install -r requirements.txt

ENV PORT=8080

# run FastAPI app using gunicorn
CMD gunicorn main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker
