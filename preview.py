"""Preview the existing Jekyll build: python3 preview.py (no Docker required)."""
import io
import re
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BUILD = Path(__file__).resolve().parent / "_site"


class PreviewHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(BUILD), **kwargs)

    def send_head(self):
        # Keep this preview confined to the generated site, including symlinks.
        path = Path(self.translate_path(self.path)).resolve()
        if not path.is_relative_to(BUILD.resolve()):
            self.send_error(403)
            return None
        if path.is_dir():
            path = path / "index.html"
        if path.is_file() and path.suffix == ".html":
            html = path.read_text(encoding="utf-8")
            # Old builds used the Jekyll bind address as their public origin.
            html = re.sub(r'https?://(?:0\.0\.0\.0|localhost|127\.0\.0\.1):4000', '', html)
            # Use the actual compiled Academic Pages theme, without overrides.
            html = re.sub(r'<link\b[^>]*href="[^"]*/assets/css/fallback\.css"[^>]*>', '', html)
            data = html.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            return io.BytesIO(data)
        return super().send_head()


if __name__ == "__main__":
    if not (BUILD / "index.html").exists():
        raise SystemExit("No generated site found in _site. Run a Jekyll build first.")
    server = ThreadingHTTPServer(("127.0.0.1", 8000), PreviewHandler)
    print("Preview: http://localhost:8000", flush=True)
    print("Run a Jekyll build again to see changes. Ctrl+C to stop.", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
