import sys
import os

filepath = sys.argv[1]
outpath = sys.argv[2]

with open(filepath, 'rb') as f:
    raw = f.read(200)

lines = []
lines.append(f"File exists: {os.path.exists(filepath)}")
lines.append(f"File size: {os.path.getsize(filepath)}")
lines.append(f"First 200 bytes (hex): {raw.hex()}")

for enc in ['utf-16', 'utf-16-le', 'utf-16-be', 'utf-8', 'utf-8-sig', 'latin-1']:
    try:
        with open(filepath, 'r', encoding=enc) as f:
            content = f.read()
        lines.append(f"Encoding: {enc}")
        lines.append(content[:5000])
        break
    except Exception as e:
        lines.append(f"Failed with {enc}: {e}")

with open(outpath, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
