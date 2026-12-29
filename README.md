# Spaware-

A personal Windows tool that [shows your current location on a map] and [records your screen to a local file and optionally streams it to an RTMP server].

## Features

- Gets your public IP location (city, region, country, ISP) from ipinfo.io
- Gets your precise location from Windows Location Services (GPS/Wi-Fi)
- Saves a map with both locations as `map.html`
- Records the screen to `recordings/` and optionally streams it live

## Requirements

- Windows 10 or 11
- Python 3.12
- FFmpeg installed and available on PATH (for streaming)
- Location services turned on in Windows settings (for the Windows location feature)

## Setup

```powershell
git clone <repository-url>
cd <project-folder>
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project folder:

```
RTMP_URL=rtmp://your-server/live/your-stream-key
```

Do not commit `.env`. It's listed in `.gitignore`.

## Usage

Find your location and save a map:

```powershell
.\.venv\Scripts\python.exe test.py
```

Record the screen (and stream if `RTMP_URL` is set). Press Ctrl+C to stop:

```powershell
.\.venv\Scripts\python.exe screenrecoder.py
```

## Output

- `map.html`: a map with the Windows location (blue) and IP location (red)
- `recordings/`: screen recordings in MP4 format

## Privacy and legal use

This tool collects location and screen content from the computer it runs on. Only use it on devices you own, or with the clear and informed consent of everyone who uses them. Recording or tracking another person without their consent may be illegal where you live.

## Notes

- Location accuracy depends on Windows and network conditions. IP location is usually only accurate to a city.
- Keep stream keys and other secrets in `.env`.

## License

[Choose a license, or state "Personal use only."]
