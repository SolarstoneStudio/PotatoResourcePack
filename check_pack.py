"""核对发布包、散文件以及同级 Potato 仓库中的默认资源配置。"""
import hashlib
import json
from pathlib import Path
import uuid
import zipfile

root = Path(__file__).resolve().parent
archive = root / "potato-resourcepack.zip"
files = [root / "pack.mcmeta", root / "pack.png"]
files.extend(p for p in (root / "assets").rglob("*") if p.is_file())
names = {p.relative_to(root).as_posix() for p in files}
main = root.parent / "Potato/src/main"
with zipfile.ZipFile(archive) as pack:
    entries = pack.namelist()
    assert len(entries) == len(set(entries)), "ZIP contains duplicate names"
    assert names == set(entries), names.symmetric_difference(entries)
    for name in sorted(names):
        data = pack.read(name)
        assert data == (root / name).read_bytes(), name
        if name.endswith((".json", ".mcmeta")):
            json.loads(data)
        if main.is_dir():
            assert data == (main / "resourcepack" / name).read_bytes(), name

digest = hashlib.sha1(archive.read_bytes()).hexdigest()
pack_id = uuid.uuid5(uuid.NAMESPACE_URL, f"https://github.com/SolarstoneStudio/PotatoResourcePack#{digest}")
if main.is_dir():
    import yaml
    config = yaml.safe_load((main / "resources/config.yml").read_text(encoding="utf-8"))["resource-pack"]
    assert config["sha1"] == digest and config["id"] == str(pack_id)
    source = (main / "java/com/potato/ResourcePack.java").read_text(encoding="utf-8")
    for value in (digest, str(pack_id), *config["urls"]):
        assert f'"{value}"' in source, value
print(f"PASS {len(files)} files, SHA-1 {digest}, UUID {pack_id}")
