"""Add or update a game in repo.json.
python add_game.py game.apk --id com.me.game --name "My Game" --version 1.0 --code 1 --desc "Fun" --url https://.../game.apk
"""
import argparse, hashlib, json, pathlib

p = argparse.ArgumentParser()
p.add_argument("apk")
for flag in ("--id", "--name", "--version", "--url"):
    p.add_argument(flag, required=True)
p.add_argument("--code", type=int, required=True)
p.add_argument("--desc", default="")
a = p.parse_args()

repo_file = pathlib.Path(__file__).with_name("repo.json")
repo = json.loads(repo_file.read_text(encoding="utf-8"))
data = pathlib.Path(a.apk).read_bytes()
repo["games"] = [g for g in repo["games"] if g["id"] != a.id] + [{
    "id": a.id, "name": a.name, "version": a.version, "versionCode": a.code,
    "description": a.desc, "apkUrl": a.url,
    "sha256": hashlib.sha256(data).hexdigest(), "size": len(data),
}]
repo_file.write_text(json.dumps(repo, indent=2), encoding="utf-8")
print("Added", a.name)
