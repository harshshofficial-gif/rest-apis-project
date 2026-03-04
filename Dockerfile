# FROM python:3.12
# EXPOSE 5000
# #EXPOSE 5000 is used to specify that the container will listen on port 5000 at runtime. This is the default port for Flask applications. When you run the container, you can map this port to a port on your host machine to access the Flask app from outside the container.
# WORKDIR /app
# #WORKDIR /app sets the working directory inside the container to /app. This means that any subsequent commands (like copying files or running the application) will be executed in this directory. When you copy your Flask app's code into the container, it will be placed in the /app directory, and when you run the Flask application, it will be executed from this location.
# RUN pip install flask
# #RUN pip install flask is used to install the Flask framework inside the Docker container. This command ensures that Flask is available for your application to run properly. When you build the Docker image, it will execute this command to set up the necessary dependencies for your Flask app.
# COPY . .
# #COPY . . is used to copy all the files from your current directory (where the Dockerfile is located) into the working directory of the container (which we set to /app). This means that your Flask application's code and any other necessary files will be included in the Docker image, allowing the application to run correctly when the container is started.
# CMD ["flask", "run", "--host", "0.0.0.0"]
#CMD ["flask", "run", "--host", "0.0.0."0"] is the command that will be executed when the Docker container starts. It tells Flask to run the application and listen on all available network interfaces (

# To build the Docker image, run:
# docker build -t flask-app .

# To run the Docker container, run:
# docker run -p 5000:5000 flask-app

# This Dockerfile sets up a simple Flask application. It uses the official Python 3.12 image, installs Flask, and runs the application on port 5000. Make sure to have your Flask app's code in the same directory as this Dockerfile for it to be copied into the container.

#---------------------
FROM python:3.12
EXPOSE 5000
WORKDIR /app
COPY requirements.txt .
#requirements.txt should contain the line 'flask' to ensure that Flask is installed when the Docker image is built. This allows the Flask application to run properly when the container is started.
RUN  pip install -r requirements.txt
#RUN pip install flask is used to install the Flask framework inside the Docker container. This command ensures that Flask is available for your application to run properly. When you build the Docker image, it will execute this command to set up the necessary dependencies for your Flask app.
COPY . .
CMD ["flask", "run", "--host", "0.0.0.0"]
#---------------------
    #docker run -dp 5005:5000 -w /app -v "${PWD}:/app" flask-smorest-api: 