# Flask starter

A minimal [Flask](https://flask.palletsprojects.com/) JSON API, served by Gunicorn, ready to
deploy on [StackBlaze](https://www.stackblaze.com).

| Route | Returns |
|---|---|
| `GET /` | an overview of the endpoints, with the Python and Flask versions |
| `GET /api/hello?name=you` | a greeting and the current time |
| `GET /health` | `{"status": "ok"}` for health checks |

## Run it locally

```sh
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python app.py            # http://localhost:8000, with reload
```

Or with Docker:

```sh
docker build -t flask-starter .
docker run --rm -p 8000:8000 flask-starter
```

## Make it yours

1. Click **Use this template** on GitHub to get your own copy of this repo.
2. Add your routes in `app.py` and your packages in `requirements.txt`.
3. Push. The **Build image** workflow publishes your image to
   `ghcr.io/<your-account>/<your-repo>` (`<VERSION>` from the `VERSION` file, plus
   `<VERSION>-<commit>`).
4. On GitHub, open the package's settings and make it public (or keep it private and give
   StackBlaze credentials for it).
5. In StackBlaze, add a service from that Docker image. The app listens on `PORT`
   (default `8000`) and answers health checks on `/health`.

## Configuration

| Variable | Default | Meaning |
|---|---|---|
| `PORT` | `8000` | port Gunicorn listens on |
| `WEB_CONCURRENCY` | `2` | Gunicorn worker processes |

## License

MIT
