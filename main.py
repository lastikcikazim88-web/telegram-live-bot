import subprocess

SOURCE = "https://cph-p2p-msl.akamaized.net/hls/live/2000341/test/master.m3u8"

cmd = [
    "ffmpeg",
    "-i", SOURCE,
    "-t", "10",
    "-f", "null",
    "-"
]

result = subprocess.run(cmd, capture_output=True, text=True)

print("FFMPEG ÇIKIŞ KODU:", result.returncode)
print(result.stderr[-3000:])
