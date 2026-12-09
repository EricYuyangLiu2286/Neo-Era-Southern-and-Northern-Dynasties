# -*- coding: utf-8 -*-
"""Open Victoria 3 with the launcher playset that contains the NESND MOD folder.

Reads launcher-v2.sqlite (read-only), writes the playset's enabled mods, in load
order, to content_load.json, then starts binaries/victoria3.exe. No new game is
started; the game opens at the main menu.

    launch_game.bat            debug mode (as the launcher's "Open game in Debug Mode")
    launch_game.bat normal     without -debug_mode
    launch_game.bat dry        only show the playset and the mod list; change nothing
"""
import json
import os
import sqlite3
import subprocess
import sys
import time
from pathlib import Path

DOCS = Path(__file__).resolve().parents[2]          # ...\Paradox Interactive\Victoria 3
MOD_DIR = DOCS / 'mod' / 'Neo-Era Southern and Northern Dynasties'
DB = DOCS / 'launcher-v2.sqlite'
CONTENT_LOAD = DOCS / 'content_load.json'
GAME = Path(r'D:\Program Files (x86)\Steam\steamapps\common\Victoria 3')
EXE = GAME / 'binaries' / 'victoria3.exe'
STEAM = Path(r'D:\Program Files (x86)\Steam\steam.exe')


def norm(p):
    return os.path.normcase(os.path.normpath(p or ''))


def running(image):
    out = subprocess.run(['tasklist', '/FI', f'IMAGENAME eq {image}', '/NH'],
                         capture_output=True, text=True, errors='replace').stdout
    return image.lower() in out.lower()


def pick_playset(con):
    found = {}
    for pid, name, active, used in con.execute(
            'select id, name, isActive, coalesce(lastUsedAt, updatedOn, createdOn) from playsets where isRemoved = 0'):
        dirs = [norm(d) for (d,) in con.execute(
            'select m.dirPath from playsets_mods pm join mods m on m.id = pm.modId '
            'where pm.playsetId = ? and pm.enabled = 1', (pid,))]
        if norm(str(MOD_DIR)) in dirs:
            found[pid] = (bool(active), str(used or ''), name)
    if not found:
        return None
    # The launcher's active playset first, then the most recently used.
    return max(found.items(), key=lambda kv: (kv[1][0], kv[1][1]))


def main():
    mode = (sys.argv[1] if len(sys.argv) > 1 else '').lower()
    if not DB.exists():
        sys.exit(f'找不到启动器数据库：{DB}')
    con = sqlite3.connect(f'file:{DB.as_posix()}?mode=ro', uri=True)
    picked = pick_playset(con)
    if not picked:
        sys.exit(f'没有哪个播放集启用了 MOD 文件夹：{MOD_DIR}\n请先在启动器里把它加进播放集。')
    pid, (active, _, name) = picked
    mods = con.execute(
        'select m.displayName, m.dirPath from playsets_mods pm join mods m on m.id = pm.modId '
        'where pm.playsetId = ? and pm.enabled = 1 order by pm.position', (pid,)).fetchall()
    con.close()

    print(f'播放集：{name}' + ('（启动器当前选中）' if active else ''))
    enabled = []
    for disp, path in mods:
        ok = Path(path).is_dir()
        print(f'  {"  " if ok else "缺"} {disp}  {path}')
        if ok:
            enabled.append({'path': path})
    if mode == 'dry':
        return

    if running('victoria3.exe'):
        sys.exit('游戏已经在运行，没有再开。')

    old = {}
    if CONTENT_LOAD.exists():
        try:
            old = json.loads(CONTENT_LOAD.read_text('utf-8-sig'))
        except ValueError:
            old = {}
    load = {
        'enabledMods': enabled,
        'disabledDLC': old.get('disabledDLC', []),
        'enabledUGC': old.get('enabledUGC', []),
    }
    CONTENT_LOAD.write_text(json.dumps(load, indent=2, ensure_ascii=False) + '\n', 'utf-8')
    print(f'已写入 {CONTENT_LOAD}')

    if not running('steam.exe') and STEAM.exists():
        print('Steam 没有运行，先启动 Steam……')
        subprocess.Popen([str(STEAM), '-silent'])
        for _ in range(60):
            time.sleep(1)
            if running('steam.exe'):
                break
        time.sleep(10)

    args = [str(EXE), '-gdpr-compliant']
    if mode != 'normal':
        args.append('-debug_mode')
    subprocess.Popen(args, cwd=str(EXE.parent),
                     creationflags=subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP)
    print('游戏已启动：' + ' '.join(args[1:]))


if __name__ == '__main__':
    main()
