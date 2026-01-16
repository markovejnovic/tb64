# tb64

Ultra-fast Python library for Base64 encoding and decoding using
[Turbo-Base64](https://github.com/powturbo/Turbo-Base64).

## Features

- Run Base64 encoding and decoding at TODO x the speed of Python's built-in `base64`
  module.
- API matches Python's built-in `base64` module, making it easy to switch.
- Supports standard and URL-safe Base64 variants.

## Installation

You can install tb64 via pip:

```bash
pip install tb64
```

## Usage

All you have to do is replace `import base64` with `import tb64 as base64`.

```python
import tb64 as base64

data = b"Hello, World!"
encoded = base64.b64encode(data)
decoded = base64.b64decode(encoded)
```

## Benchmark Results

TODO

## License

`tb64` is licensed under the GPL-3.0 License. See the [LICENSE](LICENSE.md) file for
details.
