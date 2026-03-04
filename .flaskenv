FLASK_APP=app
FLASK_DEBUG=1

#IF i run flask run on cli cli will throw error because .flaskenv is already present so 
#we need to install: pip install -r requirements.txt
#after that we can run flask run on cli and it will work without any error because .flaskenv is already present and it will read the environment variables from .flaskenv file.
