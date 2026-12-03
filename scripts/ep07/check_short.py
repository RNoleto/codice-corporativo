import subprocess
from pathlib import Path
import imageio_ffmpeg

ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
p = Path(__file__).resolve().parent.parent.parent / "producao" / "ep07" / "shorts" / "Short_Ep07_A_Recusa_de_2_Bilhoes_9x16.mp4"
print(f"Path exists: {p.exists()}, Size: {p.stat().st_size} bytes")

cmd = [ffmpeg, "-i", str(p)]
res = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
print("FFMPEG STDERR:")
for line in res.stderr.splitlines():
    if any(k in line for k in ["Duration", "Stream #0", "Video", "Audio"]):
        print(line)
