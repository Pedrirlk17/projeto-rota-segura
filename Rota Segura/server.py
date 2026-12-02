from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import json
import sqlite3

ROOT = Path(__file__).resolve().parent
WEB = ROOT / 'web'
DB = ROOT / 'data' / 'rotasegura.db'
DB.parent.mkdir(parents=True, exist_ok=True)


def connect():
    con = sqlite3.connect(DB)
    con.execute('CREATE TABLE IF NOT EXISTS app_snapshot (key TEXT PRIMARY KEY, value TEXT NOT NULL, updated_at TEXT DEFAULT CURRENT_TIMESTAMP)')
    return con


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB), **kwargs)

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()

    def do_GET(self):
        if self.path == '/api/snapshot':
            with connect() as con:
                rows = con.execute('SELECT key, value FROM app_snapshot').fetchall()
            data = {key: json.loads(value) for key, value in rows}
            body = json.dumps(data, ensure_ascii=False).encode('utf-8')
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if self.path == '/':
            self.path = '/index.html'
        super().do_GET()

    def do_POST(self):
        if self.path != '/api/snapshot':
            self.send_error(404)
            return
        try:
            length = int(self.headers.get('Content-Length', '0'))
            if length > 2_000_000:
                self.send_error(413, 'Payload muito grande')
                return
            payload = json.loads(self.rfile.read(length).decode('utf-8'))
            key, value = payload.get('key'), payload.get('value')
            if key not in ('rs_db_v1', 'rs_route_v1'):
                self.send_error(400, 'Chave inválida')
                return
            encoded = json.dumps(value, ensure_ascii=False)
            with connect() as con:
                con.execute('INSERT INTO app_snapshot(key,value,updated_at) VALUES(?,?,CURRENT_TIMESTAMP) ON CONFLICT(key) DO UPDATE SET value=excluded.value, updated_at=CURRENT_TIMESTAMP', (key, encoded))
            body = b'{"ok":true}'
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        except (ValueError, UnicodeDecodeError, json.JSONDecodeError):
            self.send_error(400, 'JSON inválido')

    def log_message(self, fmt, *args):
        print('[Rota Segura] ' + (fmt % args))


if __name__ == '__main__':
    with connect():
        pass
    server = ThreadingHTTPServer(('127.0.0.1', 8081), Handler)
    print('\n======================================')
    print(' ROTA SEGURA - NOVO VISUAL')
    print(' Servidor: http://localhost:8081')
    print(' Banco: data/rotasegura.db (SQLite)')
    print(' Para encerrar: Ctrl + C')
    print('======================================\n')
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('\nServidor encerrado.')
    finally:
        server.server_close()
