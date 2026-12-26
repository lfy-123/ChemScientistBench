"""Install public builds and locally supplied scientific software."""
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile

from chemistry_toolbox.software_management.manager import SoftwareManager
from chemistry_toolbox.src.environment_layout import environment_root, resolve_configured_path
from chemistry_toolbox.src.resources import load_resource_config
from chemistry_toolbox.scripts.configure_toolbox_resources import (
    file_checksum, install_executable, verify_data_resource, verify_single_file_resource,
)
from chemistry_toolbox.scripts.configure_censo_runtime import configure

ROOT = Path(__file__).resolve().parents[2]
PACKAGES = ROOT / ".cache/packages"
PUBLIC = {"automekin", "bagel", "critic2", "openmolcas", "openmpi_runtime"}
TOOLS = ("automekin", "bagel", "critic2", "openmolcas", "multiwfn", "gaussian",
         "vasp", "openmpi_runtime", "orca", "pyfrag")


def install_native(full):
    manager = SoftwareManager()
    manager.initialize()
    missing = []
    for name in TOOLS:
        spec = manager.manifest(name)
        target = manager.root / spec.installation_path
        if not target.is_dir():
            candidates = [p for pattern in spec.package_patterns for p in PACKAGES.glob(pattern)]
            if (PACKAGES / name).is_dir():
                candidates.append(PACKAGES / name)
            if len(candidates) > 1:
                raise SystemExit(f"Provide exactly one {name} bundle: {candidates}")
            if candidates:
                print(f"Installing {name} from {candidates[0].name}", flush=True)
                manager.install(name, package=candidates[0])
            elif name in PUBLIC:
                log = ROOT / f".cache/runtime/build-{name}.log"
                print(f"Building {name} (log: {log})", flush=True)
                with tempfile.TemporaryDirectory() as work, log.open("w") as out:
                    result = subprocess.run(
                        ["bash", ROOT / "scripts/_support/build_public.sh", name, target],
                        cwd=work, stdout=out, stderr=subprocess.STDOUT,
                    )
                    if result.returncode:
                        raise SystemExit(f"{name} build failed. See {log}")
                    manager.install(name, package=Path(work) / "bundle")
                if name == "openmpi_runtime":
                    receipt = manager.root / "receipts/openmpi_runtime/mpirun.sha256"
                    receipt.write_text(file_checksum(target / "bin/mpirun", "sha256") + "\n")
            else:
                missing.append(name)
                continue
        check = manager.verify(name)[0]
        if check["errors"]:
            raise SystemExit("; ".join(check["errors"]))
        print(f"  {name}: entrypoints OK")

    # The Conda GPAW data package supplies the reference setups.
    import gpaw_data
    setups = Path(gpaw_data.__file__).parent / "setups"
    if not (setups / "H.PBE.gz").is_file():
        raise SystemExit(f"GPAW data missing in {setups}")
    data = manager.root / "shared/scientific-data/gpaw-setups"
    if not data.exists():
        data.parent.mkdir(parents=True, exist_ok=True)
        data.symlink_to(os.path.relpath(setups, data.parent), target_is_directory=True)

    resources = load_resource_config()["resources"]
    for item in resources:
        for key in ("distribution_archive", "source_archive", "archive"):
            if key not in item:
                continue
            dst = resolve_configured_path(item[key]["path"])
            source = PACKAGES / dst.name
            if key == "source_archive" and not source.exists():
                source = ROOT / ".cache/downloads" / dst.name
            if source.is_file() and not dst.exists():
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, dst)

    verified = 0
    for item in resources:
        path = resolve_configured_path(item["path"])
        if item["kind"] == "backend_executable":
            if not path.exists():
                continue
            result = install_executable(item, verify_only=False)
        elif item["kind"] == "single_file_resource":
            if not path.exists():
                continue
            result = verify_single_file_resource(item)
        else:
            if not path.exists() and not resolve_configured_path(item["archive"]["path"]).exists():
                continue
            result = verify_data_resource(item, verify_only=False, deep=True)
        if result["errors"]:
            raise SystemExit(f"{item['id']}: " + "; ".join(result["errors"]))
        verified += 1
        print(f"  {item['id']}: verified")
    if "orca" not in missing and "openmpi_runtime" not in missing:
        configure(ROOT, environment_root())
    if missing:
        print("Not installed:", ", ".join(missing))
    print(f"Verified {verified}/{len(resources)} registered resources.")
    if full and (missing or verified != len(resources)):
        raise SystemExit("Full setup requires the bundles listed in scripts/environment/NATIVE.md")


if __name__ == "__main__":
    install_native("--full" in sys.argv)
