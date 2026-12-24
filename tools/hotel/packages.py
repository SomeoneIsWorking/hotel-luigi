"""The player's packages an install is read from (the fork's runtime/rom_source.h): names them in the install, compares them with
a copy an older install holds, and removes that copy."""

from __future__ import annotations

import json
import shlex
import subprocess

from .hosts import BASE_NSP, REPO, UPDATE_NSP, UPSTREAM, Host

READER = UPSTREAM / "runtime" / "third_party" / "switch-package-reader"
BUILD = REPO / "build" / "switch-package"
SOURCE = "targets/romfs/source.txt"


def _files(host: Host) -> dict[str, str]:
    """The packages and the key file as absolute paths on the host."""
    paths = {"game": f"{host.rom_dir}/{BASE_NSP}", "update": f"{host.rom_dir}/{UPDATE_NSP}", "keys": host.keys}
    listed = "; ".join(f"realpath -e {host.sh(p)}" for p in paths.values())
    return dict(zip(paths, host.run(f"set -e; {listed}", capture=True).splitlines(), strict=True))


def name(host: Host) -> None:
    """Write the paths into the install: what the game reads, and what the launcher's setup screen shows."""
    files = _files(host)
    text = "".join(f"{k}={v}\n" for k, v in files.items())
    source = f"{host.install}/{SOURCE}"
    state = json.dumps({"dump": files["game"], "update": files["update"], "keys": files["keys"]})
    host.run(
        f"set -e; mkdir -p \"$(dirname {host.sh(source)})\"; printf %s {shlex.quote(text)} > {host.sh(source)}\n"
        f"python3 - {host.sh(f'{host.install}/build/setup_state.json')} {shlex.quote(state)} <<'EOF'\n"
        "import json, os, sys\n"
        "path, paths = sys.argv[1], json.loads(sys.argv[2])\n"
        "state = json.load(open(path, encoding='utf-8'))\n"
        "state.update(paths)\n"
        "part = path + '.part'\n"  # a new file: the old one may be a hard link to the build tree's
        "json.dump(state, open(part, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)\n"
        "os.replace(part, path)\n"
        "EOF\n"
    )


def reader() -> str:
    """The reader's own tool, built from the revision the fork pins."""
    subprocess.run(["cmake", "-S", READER, "-B", BUILD, "-G", "Ninja", "-DCMAKE_C_COMPILER=clang"], check=True, stdout=subprocess.DEVNULL)
    subprocess.run(["cmake", "--build", BUILD], check=True, stdout=subprocess.DEVNULL)
    return str(BUILD / "switch-package")


def _copy(host: Host) -> str:
    return f"{host.install}/targets/romfs.copy"


def compare(host: Host, action: str = "compare") -> None:
    """Every file of the packages against the copy in the install (action "bench": reading speed beside it)."""
    tool = reader()
    if host.ssh:
        subprocess.run(["rsync", "-a", tool, host.rsync_target(".cache/switch-package")], check=True)
        tool = ".cache/switch-package"
    argv = " ".join(f"--{k} {shlex.quote(v)}" for k, v in _files(host).items())
    clean = f"; code=$?; rm -f {host.sh(tool)}; exit $code" if host.ssh else ""
    host.run(f"{host.quiet} {host.sh(tool)} {action} {argv} --tree {host.sh(_copy(host))}{clean}")


def set_copy_aside(host: Host) -> None:
    """The files an older install copied go beside targets/romfs, where the game cannot read them any more."""
    romfs, copy = host.sh(f"{host.install}/targets/romfs"), host.sh(_copy(host))
    host.run(f"[ ! -f {romfs}/init.data ] || {{ mv {romfs} {copy}; mkdir {romfs}; }}")


def drop_copy(host: Host) -> None:
    host.run(f"rm -rf {host.sh(_copy(host))}")
