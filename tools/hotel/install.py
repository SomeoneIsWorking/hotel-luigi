"""Installs the built game into Games/hotel-luigi in a host's home folder and gives it menu and Desktop
shortcuts. The player's settings (config/) and saves (build/userdata) in an existing install are kept."""

from __future__ import annotations

import shlex
import subprocess

from . import packages
from .hosts import DISPLAY_NAME, PRODUCT, Host

# Build intermediates the game does not read at run time (the launcher finds hlbuild as build/hlbuild, as in a release).
INTERMEDIATES = ["/build/gen_eh", "/build/obj", "/build/obj_host", "/build/obj_tables", "/build/probe",
                 "/build/game_dll.rsp", "/build/game_shim_eh.o", "/build/logs", "/build/launcher", "/build/dump", "/build/playtest",
                 "/build/perf", "/tools/hlbuild/target"]
# Where the build tree reads the game from; each install gets its own machine's files instead (packages.name).
BUILD_SOURCE = ["/targets/romfs"]
PLAYER_STATE = ["/config", "/mods", "/build/userdata", "/build/run"]
LAUNCHER = "build/hotel-luigi-game"
ICON = "launcher/ui/img/icon.png"


HLBUILD = "tools/hlbuild/target/release/hlbuild"


def _copy(host: Host, source: Host, src: str, dst: str, excludes: list[str], link: bool = False) -> None:
    """rsync `source`:`src` to `host`:`dst`; with `link` on one machine, unchanged files are hard links to `src`."""
    opts = ["-a"] + [f"--exclude={e}" for e in excludes]
    if source is host:
        link_opt = f" --link-dest={host.sh(src)}" if link else ""
        host.run(f"rsync {' '.join(shlex.quote(o) for o in opts)}{link_opt} {host.sh(src)} {host.sh(dst)}")
    elif source.ssh is None or host.ssh is None:
        # by content: the two trees hold the same translated game with other dates
        subprocess.run(["rsync", "--checksum", *opts, source.rsync_target(src), host.rsync_target(dst)], check=True)
    else:
        raise SystemExit("install: one of the two has to be this machine")


def install(host: Host, source: Host) -> None:
    """Copy `source`'s build tree into `host`'s install; settings and mods are seeded once and then left alone."""
    inst = host.sh(host.install)
    # comm holds 15 characters: hotel-luigi-game and hotel-luigi-runtime
    host.run("! pgrep -x 'hotel-luigi-gam|hotel-luigi-run' || { echo 'install: the game is running there' >&2; exit 1; }")
    host.run(f"mkdir -p {inst}/build {inst}/mods")
    _copy(host, source, source.work + "/", host.install + "/", INTERMEDIATES + BUILD_SOURCE + PLAYER_STATE, link=True)
    _copy(host, source, f"{source.work}/{HLBUILD}", f"{host.install}/build/hlbuild", [])
    _copy(host, source, source.work + "/config/", host.install + "/.seed/", [])
    host.run(f"[ -d {inst}/config ] || mv {inst}/.seed {inst}/config; rm -rf {inst}/.seed")
    packages.set_copy_aside(host)
    packages.name(host)
    shortcuts(host)


def shortcuts(host: Host) -> None:
    inst = host.sh(host.install)
    entry = (
        "[Desktop Entry]\nType=Application\n"
        f"Name={DISPLAY_NAME}\nComment=Luigi's Mansion 3, natively recompiled\n"
        f"Exec=\"$I/{LAUNCHER}\" --play\nPath=$I\nIcon=$I/{ICON}\nTerminal=false\nCategories=Game;\n"
    )
    host.run(
        f"set -e; I=$(cd {inst} && pwd)\n"
        f"cat > \"$HOME/.local/share/applications/{PRODUCT}.desktop\" <<EOF\n{entry}EOF\n"
        f"D=$(xdg-user-dir DESKTOP 2>/dev/null || echo \"$HOME/Desktop\"); mkdir -p \"$D\"\n"
        f"cp \"$HOME/.local/share/applications/{PRODUCT}.desktop\" \"$D/\"; chmod +x \"$D/{PRODUCT}.desktop\"\n"
        # openSU lists only games added to it, and adds the same file again as a second entry. It lives in
        # ~/.local/bin, which a non-interactive ssh shell has no PATH entry for. An entry of ours whose launcher is
        # elsewhere (the install moved) is removed first; `games list` prints own:ID, title and launcher, tab-separated.
        f"OSU=$(command -v opensu || echo \"$HOME/.local/bin/opensu\")\n"
        f"osu() {{ {host.quiet} \"$OSU\" \"$@\" </dev/null; }}\n"
        "if [ -x \"$OSU\" ]; then\n"
        f"    osu games list | awk -F'\\t' -v t=\"{DISPLAY_NAME}\" -v l=\"$I/{LAUNCHER}\" '$2 == t && $3 != l {{print $1}}'"
        " | while read -r id; do osu games remove \"$id\"; done\n"
        f"    osu games list | grep -qF \"$I/{LAUNCHER}\" ||"
        f" osu games add \"$HOME/.local/share/applications/{PRODUCT}.desktop\" --title \"{DISPLAY_NAME}\"\n"
        "fi\n"
    )
