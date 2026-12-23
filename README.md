# sdf-tool
Extracting, inspecting and whatnot has never been easier for the SubaZ game engine (2006, used on Metal Combat, made by Solar Studios
*Made with Claude Sonnet 5.6 low effort*

## How to run
1. You need Python 3
2. Unzip the `sdftool.zip` and you get 2 `sdftool` folders (one dir and one sub-dir)
3. Put `.sdf` files in the dir
4. Open the terminal in the dir. Run:

```
python -m sdftool list anim01.sdf
python -m sdftool extract anim01.sdf -o out_anim
python -m sdftool analyze anim01.sdf -o anim01.json
```
(replace anim01.sdf with any .sdf file, out_anim with your desired folder name and anim01.json with the json name you want)

- `list`: shows the files inside
- `extract`: saves them to a folder. Be careful it overwrites
- `analyze`: full JSON report

Linux/macOS: use `python3`. Windows: if `python` fails, use `py`.

<img width="183" height="58" alt="Screenshot 2026-12-22 124208 (1)" src="https://github.com/user-attachments/assets/f4b21705-6294-469a-afc6-76049deaa0a6" />

#### Game Details
Metal Combat is an interesting game, where you fight clankers in a junkyard. It was released December 26 2006 and was a pretty big fail, but I like it, especially its music.

Also, the maiden models are severely unoptimized, 200k vertices in 2006 is insane. There's also no LODs, which I guess isn't bad, but with this polygon and vert count it is.

The 3D models are .x they include armatures. The textures are .ppm, I've attached a file converter that converts .ppm so you don't have to go searching for file converters online.

.sbz is kinda weird because it's just references, but it actually is importable on the level editor and I have no idea what it changes.

The engine is the .exe itself, which is ALSO a level editor and debugger for the game, really cool ain't it?

***For low FPS, disable progressive meshes in the Render tab in the level editor, and it'll jump from 20fps to 100 in my experience***

***************************************************
file info

|  Type  |    A–M    |    N–Z    | Other (digits etc.) |
|--------|-----------|-----------|---------------------|
|  `.x`  |   anim02  |   anim03  |        anim01       |
| `.sbz` |  scene01  |  scene02  |       scene01       |
| `.dds` | texture01 | texture02 |      texture01      |
| `.bmp` | texture03 | texture04 |      texture03      |
| `.ppm` | texture05 | texture06 |      texture05      |
| `.jpg` | texture07 | texture08 |       texture07     |
| `.pic` | texture09 | texture10 |      texture09      |
| `.dat` |  setting  |  setting  |       setting       |

***************************************************

keybinds info (B means button + and - means up/down or left/right idk)

|    Move   |   Input   |
|-----------|-----------|
| highpunch | +Move, B1 |
| lowpunch | −Move, B1 |
| midattack | +Turn, B1 |
| high block | +Move, B2 |
| lowblock | −Move, B2 |
| midblock | −Turn, B2 |
| highkick | +Move, B3 |
| lowkick | −Move, B3 |
| midkick | +Turn, B3 |
| Bigkick | −Turn, B3 |
| jumpflip+ / − | +Turn / −Turn, B4 |
| midattack2 | B1 + B3 |
| Bigkick2 | B3 + B7 |
| bigattack1 | +Move, B7 |
| bigattack3 | −Move, B7 |
| BigPunch, bigattack | +Turn, B7 |
