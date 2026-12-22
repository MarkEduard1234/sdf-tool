# sdf-tool
Extracting, inspecting and whatnot has never been easier for the SubaZ game engine (2006, used on Metal Combat, made by Solar Studios
*Made in Python*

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

- `list`: shows the files inside
- `extract`: saves them to a folder. Be careful it overwrites
- `analyze`: full JSON report

Linux/macOS: use `python3`. Windows: if `python` fails, use `py`.

#### Game Details
Metal Combat is an interesting game, where you fight clankers in a junkyard. It was released December 26 2006 and was a pretty big fail, but I like it, especially its music.
