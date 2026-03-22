# LTX CLI - Command-line Video Generation Tool

🎬 Generate videos from text prompts using the LTX API.

## Features

- ✅ Simple command-line interface
- ✅ Text-to-video generation
- ✅ Configurable duration and resolution
- ✅ Automatic API key management
- ✅ Multiple output formats

## Installation

```bash
pip install ltx-cli
```

Or install from source:

```bash
git clone https://github.com/yazelin/ltx-cli.git
cd ltx-cli
pip install -e .
```

## Quick Start

1. **Get your API key** from [LTX Console](https://console.ltx.video/)

2. **Configure API key:**

```bash
mkdir -p ~/.config/ltx-desktop
echo "YOUR_API_KEY" > ~/.config/ltx-desktop/api-key.txt
chmod 600 ~/.config/ltx-desktop/api-key.txt
```

3. **Generate your first video:**

```bash
ltx-cli --prompt "A cute orange cat yawning in sunlight" --output cat.mp4
```

## Usage

### Basic Example

```bash
ltx-cli --prompt "Sunset over the ocean" --output sunset.mp4
```

### Custom Duration and Resolution

```bash
ltx-cli --prompt "A golden retriever running" \
        --duration 8 \
        --resolution 1280x720 \
        --output dog.mp4
```

### All Options

```
usage: ltx-cli [-h] --prompt PROMPT [--output OUTPUT] [--duration DURATION]
               [--resolution RESOLUTION] [--api-key API_KEY]

options:
  -h, --help            show this help message and exit
  --prompt, -p PROMPT   Video description text
  --output, -o OUTPUT   Output file path (default: output.mp4)
  --duration, -d DURATION
                        Video duration in seconds (default: 5)
  --resolution, -r RESOLUTION
                        Video resolution (default: 1920x1080)
  --api-key API_KEY     LTX API key (reads from ~/.config/ltx-desktop/api-key.txt if not provided)
```

## Pricing

- **Text encoding / prompt enhancement:** FREE
- **Video generation:** PAID (requires API credits)

Check your usage at [LTX Console](https://console.ltx.video/)

## API Documentation

Official LTX API docs: https://docs.ltx.video/

## Requirements

- Python 3.7+
- `requests` library
- LTX API key

## License

MIT License - see [LICENSE](LICENSE) file for details

## Contributing

Pull requests are welcome! For major changes, please open an issue first.

## Author

Yaze Lin ([@yazelin](https://github.com/yazelin))

## Links

- [LTX Official Site](https://ltx.io/)
- [LTX API Documentation](https://docs.ltx.video/)
- [GitHub Repository](https://github.com/yazelin/ltx-cli)
