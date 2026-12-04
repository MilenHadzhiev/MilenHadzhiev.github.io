# MilenHadzhiev.github.io

A static GitHub profile page whose logic is written in Python and runs in the
browser on CPython compiled to WebAssembly (`wasm32-wasip1`). GitHub Pages
serves it as plain static files, so it needs no server-side code.

## How it works

- `index.html` loads `main.wasm` (the CPython interpreter), `stdlib.zip` (the
  part of the standard library the app imports) and `app.zip` (this project's
  Python code). `js/main.js` then runs `python -m wasm_main` through
  `vendor/browser_wasi_shim.js`.
- WASI has no sockets, so Python can't make HTTP requests itself. Instead,
  `wasm_main` prints `{"need": [urls...]}`. `js/main.js` fetches those GitHub
  API URLs, writes the responses to `/data/responses.json` and runs Python
  again. Once it has everything, Python prints `{"html": "..."}` and the
  page renders it (see `net.py`).
- Run natively (not under WASI), `net.py` uses `requests` instead.

## Requirements

- Linux x86_64. The WASI SDK and wasmtime download URLs are hardcoded for it.
- Python matching `.python-version`
- `git`, `curl`, `tar` (with xz support) and a normal C build toolchain for
  compiling the native "build Python".

## Setup

```bash
python3.15 -m venv venv
source venv/bin/activate
pip install -r requirements.txt   # only needed for native runs
```

## Build

### 1. Cross-compile CPython to WASI (once, or after changing the Python version)

```bash
scripts/setup-wasi.sh            # add --quiet to send output to build/logs/
```

This installs the WASI SDK into `venv/wasi-sdk/` and `wasmtime` into
`venv/bin/`. It clones CPython at the tag in `.python-version` into
`build/cpython/`, then builds it. The build takes a while. Steps that are
already done are skipped on later runs.

### 2. Package the files for the browser (after every Python change)

```bash
python scripts/package_wasm.py
```

This writes three files to the project root:

| File         | Contents                                                  |
|--------------|-----------------------------------------------------------|
| `main.wasm`  | The WASI CPython interpreter                              |
| `stdlib.zip` | Stdlib modules listed in `STDLIB_MODULES` (stored, no zlib) |
| `app.zip`    | `APP_MODULES` and `APP_PACKAGES` from this repo           |

> **These three files are committed**, because GitHub Pages serves them
> directly. After editing any `.py` file, rerun `package_wasm.py` and commit
> the updated zips. Otherwise the live site keeps running the old code.

`js/main.js` is plain JavaScript with no build step: edit it and reload the
page.

## Run locally

Serve the project root over HTTP. Opening `index.html` as a `file://` URL
won't work, because the page has to `fetch` the wasm and zip files.

```bash
python -m http.server 8000
```

Then open <http://localhost:8000/>. Add `?user=<github-username>` to show a
different account.

### Optional: GitHub token for a higher rate limit

Without a token, the GitHub API allows 60 requests per hour. For local
development, put a personal access token in a file named `TOKEN` in the
project root. The page only reads it on `localhost`, `127.0.0.1` or `[::1]`.
The file is listed in `.gitignore`, so it is never committed or deployed.

### Native run (no WASM)

```bash
GITHUB_TOKEN=... GITHUB_USER=MilenHadzhiev python -m wasm_main
```

This prints the same JSON the browser gets, with real HTTP done by
`requests`. It's useful for debugging the Python side without rebuilding.
Both environment variables are optional.

## Important!!

- **Adding a stdlib import:** add the module to `STDLIB_MODULES` in
  `scripts/package_wasm.py`. If you don't, the page fails with an
  `ImportError` in the browser.
- **Adding an app module or package:** add it to `APP_MODULES` or
  `APP_PACKAGES` in `scripts/package_wasm.py`.
- **Changing the Python version:** update `.python-version`, the
  `STDLIB_ZIP` name in `js/main.js` (e.g. `python315.zip`) and possibly
  `WASI_SDK_VERSION` in `scripts/setup-wasi.sh`. The SDK version must match
  the one in the CPython checkout's `Platforms/WASI/config.toml`. Then delete
  `build/cpython` and rebuild.

## Deployment

Push to the branch GitHub Pages publishes from. The custom domain is set in
`CNAME`.

## License

See [LICENSE](LICENSE).
