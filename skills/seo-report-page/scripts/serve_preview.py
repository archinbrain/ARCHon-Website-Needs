"""Read-only loopback preview. This is not production authentication."""
import argparse,mimetypes
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from urllib.parse import urlsplit
def main():
 p=argparse.ArgumentParser();p.add_argument('directory',type=Path);p.add_argument('--port',type=int,default=0);a=p.parse_args();root=a.directory.resolve()
 assert all((root/n).is_file() for n in ('index.html','report.css','report.js','report.json'))
 class H(BaseHTTPRequestHandler):
  def do_POST(self):self.send_error(405)
  def do_GET(self):
   path=urlsplit(self.path).path
   if path=='/seoreport':self.send_response(308);self.send_header('Location','/seoreport/');self.end_headers();return
   known={'/':'index.html','/seoreport/':'index.html'}
   for n in ('report.css','report.js','report.json'):known['/'+n]=n;known['/seoreport/'+n]=n
   name=known.get(path)
   if not name:self.send_error(404);return
   raw=(root/name).read_bytes();self.send_response(200);self.send_header('Content-Type',(mimetypes.guess_type(name)[0] or 'application/octet-stream')+'; charset=utf-8');self.send_header('Cache-Control','no-store');self.send_header('X-Robots-Tag','noindex, nofollow, noarchive');self.send_header('Content-Security-Policy',"default-src 'self'; style-src 'self'; script-src 'self'; img-src 'self' data:; frame-ancestors 'none'; form-action 'none'; base-uri 'none'");self.end_headers();self.wfile.write(raw)
  def log_message(self,*a):pass
 server=ThreadingHTTPServer(('127.0.0.1',a.port),H);print('http://127.0.0.1:'+str(server.server_port)+'/seoreport/',flush=True);server.serve_forever()
if __name__=='__main__':main()
