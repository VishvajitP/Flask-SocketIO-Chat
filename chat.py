#!/bin/env python
import utils.http_session
import utils.transport
import utils.session
from app import create_app, socketio

app = create_app(debug=True)

if __name__ == '__main__':
    socketio.run(app)
