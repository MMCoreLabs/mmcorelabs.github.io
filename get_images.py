import os, re, ssl, subprocess, urllib.request

os.makedirs("images", exist_ok=True)
html = open("index.html", encoding="utf-8").read()
urls = list(dict.fromkeys(re.findall(r'src="(https://play-lh[^"]+)"', html)))

for n, url in enumerate(urls, 1):
    # curl ships with macOS and avoids Python's certificate errors
    tmp = f"images/img{n}.tmp"
    subprocess.run(["curl", "-fsSL", url, "-o", tmp], check=True)
    head = open(tmp, "rb").read(12)
    ext = "png" if head.startswith(b"\x89PNG") else "webp" if head[8:12] == b"WEBP" else "jpg"
    path = f"images/img{n}.{ext}"
    os.replace(tmp, path)
    html = html.replace(f'src="{url}"', f'src="{path}"')

open("index.html", "w", encoding="utf-8").write(html)
print(f"Done: {len(urls)} images saved")
