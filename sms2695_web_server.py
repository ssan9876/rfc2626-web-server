#!/usr/bin/env python3

import argparse

import sys
import itertools
import socket
from socket import socket as Socket

# A simple web server


def main():

    # Command line arguments. Use a port > 1024 by default so that we can run
    # without sudo, for use as a real server you need to use port 80.
    parser = argparse.ArgumentParser()
    parser.add_argument('--port', '-p', default=2080, type=int,
                        help='Port to use')
    args = parser.parse_args()

    # Create the server socket (to handle tcp requests using ipv4), make sure
    # it is always closed by using with statement.
    with Socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:

        # The socket stays connected even after this script ends. So in order
        # to allow the immediate reuse of the socket (so that we can kill and
        # re-run the server while debugging) we set the following option. This
        # is potentially dangerous in real code: in rare cases you may get junk
        # data arriving at the socket.
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        server_socket.bind(('', args.port))
        server_socket.listen(1)

        print("server ready")

        while True:

            with server_socket.accept()[0] as connection_socket:
                # This is a hackish way to make sure that we can receive and process multi
                # line requests.
                request=""
                received=connection_socket.recv(1024).decode('utf-8')
                request+=received
                reply = http_handle(request)
                connection_socket.sendall(reply.encode('utf-8'))

            print("\n\nReceived request")
            print("======================")
            print(request.rstrip())
            print("======================")


            print("\n\nReplied with")
            print("======================")
            print(reply.rstrip())
            print("======================")


    return 0


def http_handle(request_string):
    # use crlf as line separators
    # used to split the request
    lines = request_string.split("\r\n")
    #simple request line
    request_line = lines[0]

    #parsing our data
    try:
        method, path, version = request_line.split()
    except ValueError:
        # this is for if our request line is malformed
        # and will not crash our program
        return "HTTP/1.1 400 Bad Request\r\nConnection: close\r\n\r\n"

    # checking the version
    # if client is anything that than http/1.1
    # we reject the connection
    if version != "HTTP/1.1":
        return "HTTP/1.1 505 HTTP Version Not Supported\r\nConnection: close\r\n\r\n"

    # Checking the request to see what method is sent
    # if anything other than get we reject connection
    if method != "GET":
        return "HTTP/1.1 405 Method Not Allowed\r\nConnection: close\r\n\r\n"

    # translate / into index.html
    # so browsers know where to send data
    if path == "/":
        path = "/index.html"

    # convert our url to filename
    filename = path.lstrip("/")

    # if file exists it will read it into memory
    # set the stats to ok
    try:
        with open(filename, "r", encoding="utf-8") as f:
            body = f.read()
            status_line = "HTTP/1.1 200 OK\r\n"
    # if the file does not exist
    # we are going to return a error message to browser
    except FileNotFoundError:
        body = "<h1>404 Not Found</h1>"
        status_line = "HTTP/1.1 404 Not Found\r\n"

    # add required headers
    headers = ""
    # tells the browser what kind of data it is
    headers += "Content-Type: text/html; charset=utf-8\r\n"
    # prevent browser from hanging or cutting response early
    headers += f"Content-Length: {len(body.encode('utf-8'))}\r\n"
    # closes socket
    headers += "Connection: close\r\n"

    # build our response to browsers
    # \r\n is important as it shows the breaks between our headers
    response = status_line + headers + "\r\n" + body

    return response



if __name__ == "__main__":
    sys.exit(main())
