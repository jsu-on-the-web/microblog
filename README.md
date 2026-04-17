# Microblog

Working through [The Flask Mega Tutorial](https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-i-hello-world)



---

We'll use a venv (*virtual environment*) to have a complete copy of the Python interpreter within our project, so we lessen the headaches regarding package versions and such.



```python
python3 -m venv venv

# Then run this to start it up
source venv/bin/activate
```
With this we can install flask locally using the `pip install` command.

You can run the flask server on any port using the `--port` command. 

```python
flask run --port 5001
```

With a `.flaskenv` file (`pip install python-dotenv`), you can persist environment vlues (like `FLASK_APP`). 

Flask comes with **Jinja**, a HTML-based templating language. Stick your templates in a `templates` folder in your `app` directory.