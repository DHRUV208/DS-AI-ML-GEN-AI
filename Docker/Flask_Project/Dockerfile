#base image
FROM python:3.9

# work dir
WORKDIR /app


# copy
COPY . /app


# run
RUN  pip install -r requirements.txt

# expose ports
EXPOSE 5001

# run cmnd
CMD ["python", "app.py"]
