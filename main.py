from fastapi import FastAPI

app= FastAPI()

@app.get('/')
def Home():
    return {"reponse": "Home"}

































#m fastapi dev main.py
# uvicorn main:app --reload


#!Question
'''
=> express has this app.listen() , why doesnt the same is
# thier for,fastapi and also how to alot a manual port in fastapi 

'''

#! Answer:

'''
The difference comes from who owns the server.

Express: Express creates the HTTP server

In Express, app.listen() is just a convenience method that creates a Node.js HTTP server and starts listening.


#? Code 
const express = require("express");

const app = express();

app.get("/", (req, res) => {
    res.send("Hello");
});

app.listen(3000, () => {
    console.log("Server running on port 3000");
});

#? ------
Internally, it's roughly equivalent to:

const http = require("http");

const server = http.createServer(app);
server.listen(3000);

So Express itself starts the server.


'''

'''
FastAPI: FastAPI only defines the application

FastAPI is just the ASGI application. 
It does not include an HTTP server.

-------------------------------------------
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello"}
--------------------------------------------


Something else (an ASGI server) must run it.

The most common ASGI servers are:

Uvicorn
Hypercorn
Daphne

That's why you usually run:

uvicorn main:app

where

main → filename (main.py)
app → FastAPI object
Why this design?

Python web frameworks separate:

Application
Server
FastAPI app
      │
      ▼
 ASGI Server (Uvicorn)
      │
      ▼
 HTTP Requests

This lets you swap servers without changing your application.

#!How to specify a port?
Option 1: Command line (most common)
uvicorn main:app --host 0.0.0.0 --port 8000

or

uvicorn main:app --port 3000


Option 2: Inside Python (similar to Express)

You can manually start Uvicorn:

from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/")
def home():
    return {"hello": "world"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=3000)

Now you can simply run:

python main.py

This feels very similar to Express's:

app.listen(3000);

-----------------------------------------------------------
Comparison
Express	                             FastAPI
Defines routes	                     Defines routes
Starts server with app.listen() 	 Needs an ASGI server like Uvicorn
app.listen(3000)	                 uvicorn.run(app, port=3000)

So the closest equivalent to Express's app.listen() in FastAPI is:

import uvicorn

uvicorn.run(app, host="0.0.0.0", port=3000)

The reason FastAPI doesn't have an app.listen() method is that the framework intentionally leaves the responsibility of serving HTTP requests to an external ASGI server, making the application independent of the server implementation.


'''