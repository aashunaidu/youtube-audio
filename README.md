# 🎧 YouTube → Auto Podcast Converter

> A Python tool that downloads **YouTube songs or playlists** and automatically converts them into high-quality audio files (`.mp3`) for offline listening.  
> Supports **single video** or **entire playlist downloads**, with parallel processing for speed.  

---

## ⚙️ Features

- 🎵 Download single YouTube videos or entire playlists  
- 🧠 Automatically detects playlist vs. video links  
- ⚡ Multi-threaded downloads (configurable for speed)  
- 🎚 Converts audio to **MP3** (default) with custom bitrate  
- 💾 Auto-sanitized filenames for Windows  
- ✅ FFmpeg-based conversion with metadata  
- 📁 Saves all files neatly inside an `Audio/` folder  
- 🧍 Simple command-line interface (no extra setup)

---

## 🧰 Requirements

- Python **3.9 or higher** (recommended: 3.11)  
- [FFmpeg](https://www.gyan.dev/ffmpeg/builds/) installed and added to PATH  
- Dependencies:  
  ```bash
  pip install yt-dlp colorama
  ```

---

## 🪟 Setting Up FFmpeg (Windows)

### 🔹 Step 1: Download FFmpeg
1. Go to **https://www.gyan.dev/ffmpeg/builds/**
2. Download the latest **"ffmpeg-8.0-full_build.zip"**
3. Extract it to a safe location, for example:
   ```
   C:\ffmpeg-8.0-full_build\
   ```

### 🔹 Step 2: Add FFmpeg to Environment Variables
1. Press **Win + R**, type `sysdm.cpl`, and press Enter.  
2. Go to **Advanced → Environment Variables**.  
3. Under **System variables**, find `Path` and click **Edit**.  
4. Add this new line:  
   ```
   C:\ffmpeg-8.0-full_build\bin
   ```
5. Click **OK** everywhere and restart your terminal.

### ⚡ Temporary Method (if environment variable fails)
If FFmpeg is not recognized, you can temporarily set it using this command before running the script:

```bash
set PATH=%PATH%;C:\ffmpeg-8.0-full_build\bin
```

> This only works for the **current command prompt session**.  
> To make it permanent, follow the steps above to edit system variables.

---

## 🚀 Installation

1. Clone or download this repository:
   ```bash
   git clone https://github.com/yourusername/youtube-audio-converter.git
   cd youtube-audio-converter
   ```

2. Install dependencies:
   ```bash
   pip install yt-dlp colorama
   ```

3. (Optional) Verify FFmpeg:
   ```bash
   ffmpeg -version
   ```

4. Run the script:
   ```bash
   python main.py
   ```

---

## 🧠 How It Works

1. When you start the program, it creates an **Audio/** folder.  
2. It asks for a **YouTube link**:
   - Paste a **single video link** → downloads one song.
   - Paste a **playlist link** → downloads all videos in parallel.  
3. Audio is saved in MP3 format (`192 kbps` by default).  
4. The tool automatically cleans up filenames and adds metadata.  

---

## ⚙️ Configuration

You can modify these constants at the top of the script:

```python
OUTPUT_DIR = Path.cwd() / "Audio"  # Output folder
AUDIO_FORMAT = "mp3"               # mp3 / m4a
MP3_KBPS = 192                     # Bitrate quality
MAX_THREADS = 4                    # Parallel downloads
```

To increase speed, you can raise `MAX_THREADS` (e.g., 8), but it may increase CPU usage.

---

## 🧩 Example Usage

### Download a single video
```
Link> https://www.youtube.com/watch?v=abcd1234
```
✔ Saved: `My Song.mp3`

### Download an entire playlist
```
Link> https://www.youtube.com/playlist?list=PLxyz1234
```
✅ Automatically downloads all songs in the playlist with progress tracking.

---

## 💡 Tips

- Use **Ctrl + C** or type **q** to quit anytime.
- Filenames are automatically cleaned for Windows safety.
- If download errors occur, check your internet connection or update `yt-dlp`:
  ```bash
  pip install -U yt-dlp
  ```

---

## ⚠️ Notes

- This tool is for **personal educational use only**.  
- Respect YouTube’s **terms of service**.  
- Downloading copyrighted material without permission is illegal in some regions.

---

## 🧑‍💻 Author

**Python Student Project**  
Created for practice and fun — still evolving, so bugs may exist!  
Feel free to contribute, test, or suggest improvements.

---

## 🏁 License

This project is released under the **MIT License**.  
You can freely modify and distribute it with attribution.
