# RFC-Compliant Web Server (from scratch)

A minimal HTTP web server written in Python using only raw sockets — no web
framework. Built to understand the HTTP protocol at the wire level by
implementing it directly against the RFC specification.

## What it does

- Opens a TCP listening socket and accepts incoming HTTP connections
- Parses raw HTTP requests and returns spec-compliant HTTP responses
- Sets `SO_REUSEADDR` for immediate socket reuse during development
- Runs on a configurable non-privileged port (default 2080)

## Why I built it

Almost everything in web security assumes you understand how HTTP actually
works. Writing a server from sockets up — rather than importing one — forced me
to learn request/response structure, headers, and status codes at the protocol
level, which is foundational for analyzing web traffic and web-based attacks.

## Usage

```bash
python sms2695_web_server.py --port 2080
```

Then visit `http://localhost:2080` in a browser.

## What I learned

TCP socket programming, the structure of HTTP requests and responses, why
ports below 1024 need elevated privileges, and how a request becomes a rendered
page — knowledge that underpins understanding web application security.
