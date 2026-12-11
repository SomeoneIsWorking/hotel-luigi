"""Builds the game on a host from the pinned upstream and the user's dump: hlbuild, `hlbuild setup`, the launcher."""

from __future__ import annotations

import subprocess

from .hosts import BASE_NSP, UPDATE_NSP, UPSTREAM, Host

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
    """Copy the pinned upstream source into the host's build tree, keeping its build outputs."""
    host.run(f"mkdir -p {host.sh(host.work)}")
    argv = ["rsync", "-a", "--delete"]
    for e in SYNC_EXCLUDES:
        argv += ["--exclude", e]
    argv += [f"{UPSTREAM}/", host.rsync_target(host.work) + "/"]
    subprocess.run(argv, check=True)


def build(host: Host, from_step: str | None = None) -> None:
    sync(host)
    work = host.sh(host.work)
    dump = host.sh(f"{host.rom_dir}/{BASE_NSP}")
    update = host.sh(f"{host.rom_dir}/{UPDATE_NSP}")
    host.run(
        f"set -e; cd {work}; export CPATH={FFMPEG_INCLUDE} HLBUILD_GLSLANG_LIBS='{GLSLANG_LIBS}'\n"
        f"if [ -x \"{USER_LLD}/bin/ld.lld\" ]; then export PATH=\"{USER_LLD}/bin:$PATH\""
        f" LD_LIBRARY_PATH=\"{USER_LLD}/lib64${{LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}}\"; fi\n"
        f"cargo build -j{JOBS} --release --manifest-path tools/hlbuild/Cargo.toml\n"
        f"tools/hlbuild/target/release/hlbuild setup --jobs {JOBS} --dump {dump} --update {update}"
        f" --keys {host.sh(host.keys)}{' --from ' + from_step if from_step else ''}\n"
        "cmake -S launcher -B build/launcher -G Ninja -DCMAKE_BUILD_TYPE=Release\n"
        f"cmake --build build/launcher -j{JOBS}\n",
        in_box=True,
    )
