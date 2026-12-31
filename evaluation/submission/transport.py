"""Transport a single review archive through GitHub's per-attachment limit."""
from contextlib import contextmanager
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_STORED, ZipFile

MAX_ATTACHMENT = 25_000_000
PART_BYTES = 24_000_000
MAX_PARTS = 4
MAX_MULTIPART = PART_BYTES * MAX_PARTS
MAX_ARCHIVE = 512_000_000
MAX_RESULTS = 16 * 1024**2
FORMAT = "chemscientistbench.upload.v1"


def part_count(size):
    if size > MAX_ARCHIVE:
        raise ValueError("Submission exceeds 512 MB. Reduce embedded report data before exporting.")
    if size > MAX_MULTIPART:
        return 0  # Send the full archive by public link instead of issue attachments.
    return 1 if size <= MAX_ATTACHMENT else (size + PART_BYTES - 1) // PART_BYTES


def part_name(index):
    return f"submission-{index:02d}.zip"


def split_archive(file, count):
    """Keep the inspectable source ZIP. Upload the numbered ZIPs only."""
    size = file.stat().st_size
    if not 2 <= count <= MAX_PARTS or size > min(MAX_MULTIPART, count * (MAX_ATTACHMENT - 1024)):
        raise ValueError("Archive exceeds the upload capacity")
    folder = file.parent / "upload"
    folder.mkdir()
    digest = hashlib.sha256()
    with file.open("rb") as src:
        while block := src.read(2**20):
            digest.update(block)
        src.seek(0)
        for i in range(1, count + 1):
            header = dict(format=FORMAT, index=i, count=count, size=size, sha256=digest.hexdigest())
            dest = folder / part_name(i)
            with ZipFile(dest, "w", ZIP_STORED) as part:
                part.writestr("part.json", json.dumps(header))
                part.writestr("data.bin", src.read((size + count - 1) // count))
            if dest.stat().st_size > MAX_ATTACHMENT:
                raise ValueError(f"{dest.name} exceeds 25 MB")


def read_header(part):
    if (sorted(part.namelist()) != ["data.bin", "part.json"]
            or part.getinfo("part.json").file_size > 1024
            or any(e.compress_type != ZIP_STORED for e in part.infolist())):
        raise ValueError("Invalid ZIP part inventory")
    header = json.loads(part.read("part.json"))
    if not isinstance(header, dict) or header.get("format") != FORMAT:
        raise ValueError("Unknown upload format")
    return header


@contextmanager
def assembled(file):
    """Yield the original archive or a temporary, verified copy assembled from trusted names."""
    path = Path(file)
    with ZipFile(path) as src:
        header = read_header(src) if "part.json" in src.namelist() else None
    if header is None:
        yield path
        return
    count, size = header.get("count"), header.get("size")
    if (type(count) is not int or not 2 <= count <= MAX_PARTS or type(size) is not int
            or not 0 < size <= MAX_MULTIPART or header.get("index") != 1 or not header.get("sha256")):
        raise ValueError("Expected a valid first part: submission-01.zip")
    with TemporaryDirectory() as temp:
        target = Path(temp) / "submission.zip"
        digest = hashlib.sha256()
        with target.open("wb") as out:
            for index in range(1, count + 1):
                item = path if index == 1 else path.with_name(part_name(index))
                if item.is_symlink() or not item.is_file():
                    raise ValueError("Missing ZIP part: " + item.name)
                if item.stat().st_size > MAX_ATTACHMENT:
                    raise ValueError("Oversized ZIP part: " + item.name)
                with ZipFile(item) as part:
                    if read_header(part) != dict(header, index=index):
                        raise ValueError("Mismatched ZIP part: " + item.name)
                    with part.open("data.bin") as src:
                        while block := src.read(2**20):
                            if out.tell() + len(block) > size:
                                raise ValueError("Invalid assembled size")
                            out.write(block)
                            digest.update(block)
        if target.stat().st_size != size or digest.hexdigest() != header["sha256"]:
            raise ValueError("Assembled ZIP failed the size or SHA-256 check")
        with ZipFile(target) as z:
            if (z.getinfo("results.json").file_size > MAX_RESULTS
                    or json.loads(z.read("results.json")).get("upload_parts") != count):
                raise ValueError("ZIP part count disagrees with results.json")
        yield target
