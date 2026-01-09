# QRInstil

A Python CLI tool for generating QR codes with an embedded icon.

## Usage
Install using uv
```bash
uv tool install git+https://github.com/ryangadams/qrinstil
```

Or pipx

```bash
pipx install git+https://github.com/ryangadams/qrinstil

```

Then execute the `qri` command from anywhere

```bash
qri "https://your.example.com/url"
```

## Usage example

`qri https://instil.co`

![](./qr_instil_co.png)


## Development stuff…

If you've cloned the repo, you can execute the script directly.

```bash
python main.py [URL]
# or
uv run main.py [URL]
```

Default URL: `https://instil.co`

## Features

- Generate QR codes with an embedded Instil icon
- Outputs to the current directory with the url encoded in the filename

## Requirements
This has been developed with [uv](https://docs.astral.sh/uv/), so all you need do is 

```bash
uv sync
```

It also supports pip via the requirements.txt file


```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

The Instil icon file is located at `images/icon-black.png`.
