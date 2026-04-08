import http.server
import os
os.chdir('/Users/josh/Documents/Claude Code/Test/word-trail')
http.server.test(HandlerClass=http.server.SimpleHTTPRequestHandler, port=3400, bind='127.0.0.1')
