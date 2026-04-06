# tap-canny

`tap-canny` is a Singer tap for [Canny](https://canny.io/), a customer feedback management platform.

Built with the [Hotglue Singer SDK](https://github.com/hotgluexyz/HotglueSingerSDK) for Singer Taps.

## Installation

```bash
pip install tap-canny
```

Or install directly from the repository:

```bash
pip install git+https://github.com/hotgluexyz/tap-canny.git
```

## Configuration

### Accepted Config Options

| Setting       | Required | Description                                                                 |
|---------------|----------|-----------------------------------------------------------------------------|
| `api_key`     | Yes      | Canny API key. Found in Your Canny Subdomain > Settings > API               |
| `access_token`| No       | Populated automatically from `api_key` via `access_token_support`           |

Example `config.json`:

```json
{
  "api_key": "your_canny_api_key"
}
```

A full list of supported settings and capabilities for this tap is available by running:

```bash
tap-canny --about
```

### Source Authentication and Authorization

This tap uses Canny's API key authentication. You can obtain your API key from:

**Your Canny Subdomain → Settings → API**

The `access_token_support` classmethod aliases the `api_key` as `access_token` so the Hotglue platform can fetch it uniformly across connectors.

## Usage

```bash
tap-canny --version
tap-canny --help
tap-canny --config .secrets/config.json --about
```

## Developer Resources

### Initialize your Development Environment

```bash
python -m venv .venv
.venv/bin/pip install -e .
```

### Run Linting

```bash
.venv/bin/pip install ruff
.venv/bin/ruff check .
```
