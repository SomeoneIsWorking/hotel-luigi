"""Builds the game on a host from the pinned upstream and the user's dump: hlbuild, `hlbuild setup`, the launcher."""

from __future__ import annotations

import subprocess

from . import art
from .hosts import BASE_NSP, REPO, UPDATE_NSP, UPSTREAM, Host

JOBS = 6
# Fedora installs the FFmpeg headers under /usr/include/ffmpeg; hlbuild looks for <libavformat/avformat.h>.
FFMPEG_INCLUDE = "/usr/include/ffmpeg"
# Fedora ships glslang as static C++ archives, so the C-linked shader shim needs their C++ dependencies named.
GLSLANG_LIBS = "-lglslang -lglslang-default-resource-limits -lSPIRV-Tools-opt -lSPIRV-Tools -lstdc++ -lm"
# Fedora has no lld unless the user installs it with sudo. Fedora's own lld packages unpacked here
# (`dnf download lld lld-libs` + rpm2cpio, docs/setup.md) are used when present.
USER_LLD = "$HOME/.local/opt/lld/usr"
# What hlbuild writes into the checkout (upstream .gitignore); the sync keeps it.
SYNC_EXCLUDES = [".git", "/build", "/targets", "/tools/hlbuild/target", "/runtime/gen", "/runtime/obj_host", "/dump",
                 "/cache", "/deps", "/prebuilt", "/userdata", "/mods", "/notes", "/lifter/eh_main_tables.json"]


def sync(host: Host) -> None:
    """Copy the pinned upstream source and the button art into the host's build tree, keeping its build outputs."""
    host.run(f"mkdir -p {host.sh(host.work)}")
    argv = ["rsync", "-a", "--delete"]
    for e in SYNC_EXCLUDES:
        argv += ["--exclude", e]
    argv += [f"{UPSTREAM}/", host.rsync_target(host.work) + "/"]
    subprocess.run(argv, check=True)
    drawn = REPO / "build" / "art"
    art.write(drawn)
    host.run(f"mkdir -p {host.sh(host.work + '/runtime/gen')}")
    subprocess.run(["rsync", "-a", f"{drawn}/", host.rsync_target(host.work + "/runtime/gen") + "/"], check=True)


def _env(host: Host) -> str:
    """What hlbuild needs to find on Fedora, as the head of a shell script run in the build tree."""
    return (
        f"set -e; cd {host.sh(host.work)}; export CPATH={FFMPEG_INCLUDE} HLBUILD_GLSLANG_LIBS='{GLSLANG_LIBS}'\n"
        f"if [ -x \"{USER_LLD}/bin/ld.lld\" ]; then export PATH=\"{USER_LLD}/bin:$PATH\""
        f" LD_LIBRARY_PATH=\"{USER_LLD}/lib64${{LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}}\"; fi\n"
    )


def build(host: Host, from_step: str | None = None, jobs: int = JOBS) -> None:
    sync(host)
    dump = host.sh(f"{host.rom_dir}/{BASE_NSP}")
    update = host.sh(f"{host.rom_dir}/{UPDATE_NSP}")
    host.run(
        _env(host) + f"cargo build -j{jobs} --release --manifest-path tools/hlbuild/Cargo.toml\n"
        f"tools/hlbuild/target/release/hlbuild setup --jobs {jobs} --dump {dump} --update {update}"
        f" --keys {host.sh(host.keys)}{' --from ' + from_step if from_step else ''}\n"
        "cmake -S launcher -B build/launcher -G Ninja -DCMAKE_BUILD_TYPE=Release\n"
        f"cmake --build build/launcher -j{jobs}\n",
        in_box=True,
    )


def build_runtime(host: Host, jobs: int = JOBS) -> None:
    """The runtime and the final link in a tree that is already built; the lifted game is not compiled again."""
    sync(host)
    host.run(
        _env(host) + f"cargo build -j{jobs} --release --manifest-path tools/hlbuild/Cargo.toml\n"
        f"nice taskset -c 0-{jobs - 1} tools/hlbuild/target/release/hlbuild link\n",
        in_box=True,
    )
