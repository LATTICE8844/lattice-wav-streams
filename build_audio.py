"""Assemble the owner's exact WAVs for native HTTP range playback on Pages.

Only the published artifact contains the large WAVs; Git stores this small
builder and the already approved source hashes. No audio conversion is involved.
"""
import hashlib
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urljoin


def build():
    manifest = json.loads(Path("original-wavs.json").read_text())
    base = urljoin("https://lattice8844.github.io/", manifest["assetBase"])
    output = Path("_site")
    folder = output / "v1"
    folder.mkdir(parents=True, exist_ok=True)
    receipts = []
    selected = {name.strip() for name in os.environ.get("WAV_TRACKS", "").split(",") if name.strip()}
    assert selected <= manifest["tracks"].keys(), "Unknown original track selection"
    for name, track in manifest["tracks"].items():
        if selected and name not in selected:
            continue
        path = folder / (name + ".wav")
        temporary = path.with_suffix(".partial")
        digest = hashlib.sha256()
        total = 0
        with temporary.open("wb") as target:
            for part in track["chunks"]:
                assert part["start"] == total, "Source pieces must be contiguous"
                chunk_digest = hashlib.sha256()
                count = 0
                request = Request(urljoin(base, part["file"]), headers={"User-Agent": "Lattice-original-WAV-publication"})
                with urlopen(request, timeout=90) as response:
                    while data := response.read(1024 * 1024):
                        count += len(data)
                        assert count <= part["size"], "Unexpected source piece size"
                        target.write(data)
                        chunk_digest.update(data)
                        digest.update(data)
                assert count == part["size"], "Incomplete original source piece"
                assert chunk_digest.hexdigest() == part["sha256"], "Source piece hash mismatch"
                total += count
        assert total == track["bytes"], "Original WAV byte count mismatch"
        assert digest.hexdigest() == track["sha256"], "Original WAV hash mismatch"
        temporary.replace(path)
        receipt = {"file": "v1/" + path.name, "bytes": total, "sha256": digest.hexdigest()}
        receipts.append(receipt)
        print("PASS", json.dumps(receipt), flush=True)
    assert sum(item["bytes"] for item in receipts) < 1_000_000_000, "Pages size limit exceeded"
    (output / "integrity.json").write_text(json.dumps(receipts, indent=2) + "\n")
    (output / ".nojekyll").touch()
    (output / "index.html").write_text("<!doctype html><title>LATTICE original WAV audio</title><p>Original WAV audio assets for The Threshing Floor.</p><a href='https://lattice8844.github.io/'>Return to website</a>")


if __name__ == "__main__":
    build()
