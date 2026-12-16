# Python Socket Quote Server

This is my server / client Python socket quote communication project. (Or the S.C.P.S.Q.C.P. for short.) One terminal will run the server, and clients can connect to that server over localhost to recieve a random quote from the server.

## Instructions for Build and Use

Steps to build the software:

1. Install Python from the Microsoft store, or any way you'd like.
2. Open two terminals, then `cd (directory to the project)` in both.
3. Ensure that Python is installed in one of the terminals with `python --version`

Instructions for using the software:

1. Run `python server.py` in the first terminal to create the server.
2. Then run `python client.py` in the second terminal to create a client that will send a random amount from 1–3 requests to the server. The server will then provide a random quote for each request.

## Development Environment

To recreate the development environment, you need the following software and/or libraries with the specified versions:

* Python 3.13.14

## Useful Websites to Learn More

I found these websites useful in developing this software:

* [Python Socket Programming HOWTO](https://docs.python.org/3/howto/sockets.html)
* [Python match statement tutorial](https://docs.python.org/3/tutorial/controlflow.html)
* [Python socket module documentation](https://docs.python.org/3/library/socket.html)

## Future Work

The following items I plan to fix, improve, and/or add to this project in the future:

* I added a match-case statement to possibly add more commands in the future.
* A terminal on the client that prompts the user on what command they would like to execute.