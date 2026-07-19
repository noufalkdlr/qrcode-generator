# qrify

A simple, interactive command-line tool to generate QR codes from any text or URL.

## Features

- **Two output formats** — PNG (image) or SVG (vector, scalable)
- **Two styles** — classic squares or dotted (rounded) modules
- **High error correction** — QR codes stay scannable even if partially damaged or covered
- **Interactive prompts** — just run `qrify` and answer the prompts, no need to remember flags
- **Flag support** — pass everything upfront for quick, scriptable use
- **Auto-generated filenames** — if you don't provide a name, one is created automatically

## Installation

### Arch Linux (AUR)

Using an AUR helper like `yay` or `paru`:

```bash
yay -S qrify
```

### Windows / macOS / other Linux

Download the latest binary for your platform from the [Releases page](https://github.com/noufalkdlr/qrcode-generator/releases):

- **Windows** — `qrify-windows.exe`
- **macOS** — `qrify.dmg` (or the raw `qrify-macos` binary)
- **Linux (non-Arch)** — `qrify-linux`

For macOS/Linux, make the binary executable and run it directly:

```bash
chmod +x qrify-linux
./qrify-linux
```

On Windows, run it from PowerShell using:

```powershell
.\qrify.exe
```

### From source

```bash
uv sync
uv run qrify
```

## Usage

### Interactive mode

Just run the command and answer the prompts:

```bash
qrify
```

### Using flags

```bash
qrify --data "https://noufal.me" --format png --style dots --name my-qrcode
```

### Options

| Flag       | Short | Description                                            |
| ---------- | ----- | ------------------------------------------------------ |
| `--data`   | `-d`  | URL or text to encode                                  |
| `--format` | `-f`  | Output format: `png` or `svg`                          |
| `--style`  | `-s`  | QR code style: `square` (classic) or `dots` (circular) |
| `--name`   | `-n`  | Output filename, without extension                     |

Any flag you skip will be asked for interactively.

## Output

Generated QR codes are saved to your `Downloads` folder.
