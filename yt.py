import os
import re
import sys
import threading
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from colorama import Fore, Style, init

init(autoreset=True)

try:
    import yt_dlp
except ImportError:
    print("yt-dlp is not installed.\nRun: pip install yt-dlp")
    sys.exit(1)

# ------------ CONFIG ------------
OUTPUT_DIR = Path.cwd() / "Audio"
AUDIO_FORMAT = "mp3"
MP3_KBPS = 320
MAX_THREADS = 4  # how many downloads in parallel

# ------------ HELPERS ------------
INVALID_WIN_CHARS = r'<>:"/\\|?*'
INVALID_WIN_NAMES = {"CON", "PRN", "AUX", "NUL", *(f"COM{i}" for i in range(1, 10)), *(f"LPT{i}" for i in range(1, 10))}

def sanitize(name: str) -> str:
    name = "".join(ch for ch in name if ch not in INVALID_WIN_CHARS)
    name = re.sub(r"[\x00-\x1f]", "", name)
    name = re.sub(r"\s+", " ", name).strip().rstrip(" .")
    if not name or name.upper() in INVALID_WIN_NAMES:
        name = f"_{name or 'NA'}_"
    return name

def human_size(n):
    units = ["B", "KB", "MB", "GB"]
    for u in units:
        if n < 1024:
            return f"{n:.1f} {u}"
        n /= 1024
    return f"{n:.1f} TB"

def ensure_ffmpeg():
    from shutil import which
    if which("ffmpeg") is None:
        print(Fore.YELLOW + "\n[!] FFmpeg not found — please install or add to PATH.")
        print("Download from: https://www.gyan.dev/ffmpeg/builds/\n")

# ------------ DOWNLOAD CORE ------------
def download_single(entry_url: str, out_dir: Path, audio_format: str, kbps: int):
    """Download and convert one YouTube video."""
    opts = {
        "format": "bestaudio/best",
        "outtmpl": str(out_dir / "%(title)s.%(ext)s"),
        "quiet": True,
        "no_warnings": True,
        "windowsfilenames": True,
        "postprocessors": [
            {"key": "FFmpegExtractAudio", "preferredcodec": audio_format, "preferredquality": str(kbps)},
            {"key": "FFmpegMetadata"},
        ],
    }
    try:
        with yt_dlp.YoutubeDL(opts) as ydl:
            info = ydl.extract_info(entry_url, download=True)
        return sanitize(info.get("title", "untitled"))
    except Exception as e:
        return f"[ERROR] {entry_url}: {e}"

def process_url(url: str, out_dir: Path, audio_format: str, kbps: int):
    """Detect if playlist or video and handle accordingly."""
    with yt_dlp.YoutubeDL({"quiet": True, "extract_flat": True}) as ydl:
        try:
            info = ydl.extract_info(url, download=False)
        except Exception:
            info = None

    if info and info.get("_type") == "playlist":
        entries = [e["url"] for e in info.get("entries", []) if e]
        total = len(entries)
        print(Fore.CYAN + f"\n[Playlist] {sanitize(info.get('title') or 'Untitled')} — {total} videos\n")

        with ThreadPoolExecutor(max_workers=MAX_THREADS) as ex:
            futures = {ex.submit(download_single, e, out_dir, audio_format, kbps): e for e in entries}
            completed = 0
            for future in as_completed(futures):
                result = future.result()
                completed += 1
                if "[ERROR]" in result:
                    print(Fore.RED + f"✗ ({completed}/{total}) {result}")
                else:
                    print(Fore.GREEN + f"✔ ({completed}/{total}) Saved: {result}.{audio_format}")
        print(Fore.CYAN + f"\n✅ Finished downloading {completed}/{total} videos.\n")

    else:
        print(Fore.CYAN + "\n[Single Video Detected]\n")
        result = download_single(url, out_dir, audio_format, kbps)
        if "[ERROR]" in result:
            print(Fore.RED + result)
        else:
            print(Fore.GREEN + f"✔ Saved: {result}.{audio_format}")
        print(Fore.CYAN + "\n✅ Done.\n")

# ------------ MAIN LOOP ------------
def main_loop():
    ensure_ffmpeg()
    out_dir = OUTPUT_DIR.expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    print(Fore.MAGENTA + Style.BRIGHT + "\n🎧 YouTube → Auto Podcast Converter")
    print(Fore.YELLOW + "Paste a YouTube VIDEO or PLAYLIST link. Type 'q' to quit.")
    print(Fore.BLUE + f"Output folder: {out_dir}\n")

    while True:
        try:
            url = input(Fore.WHITE + "Link> ").strip().strip('"').strip("'")
        except (EOFError, KeyboardInterrupt):
            print("\nBye!")
            break

        if not url:
            continue
        if url.lower() in {"q", "quit", "exit"}:
            print("Bye!")
            break

        process_url(url, out_dir, AUDIO_FORMAT, MP3_KBPS)

if __name__ == "__main__":
    main_loop()
