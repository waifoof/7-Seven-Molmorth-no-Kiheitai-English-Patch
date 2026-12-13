# 7 (Seven): The Cavalry of Molmorth — English Patch (PS2)

An English translation of **セブン ～モールモースの騎兵隊～ (7 \~Molmorth no Kiheitai\~)**, Namco's 2000 PlayStation 2 strategy RPG. A small band of cavalry sets out from a frontier village to gather the scattered Magic Stones and stand against the Demon King, in a world drawn like a hand-painted storybook.

The patch covers the whole game: the main story, every menu and the hand-drawn labels, the movie subtitles, the ending credits, and the unlockable **Almesera Chronicles** mode.

![Story scene](screenshots/story-cathedral.png)

![Story scene](screenshots/story-prelate.png) ![Battle](screenshots/battle.png)
![World map](screenshots/world-map.png) ![Reference](screenshots/reference.png)
![Extras](screenshots/extras.png) ![Hall of Fame](screenshots/hall-of-fame.png)
![Enemy info](screenshots/enemy-info.png) ![Ending credits](screenshots/credits.png)
![Almesera Chronicles](screenshots/chronicles-title.png)

## Download

Get the patch from the [Releases](../../releases) page. There are two downloads:

- **Seven-English-Patch-v1.0-xdelta.zip**: a standard `.xdelta` patch, for Delta Patcher or xdelta3.
- **Seven-English-Patch-v1.0.zip**: the Python patcher, which also accepts other dumps of the v2.00 disc and folders of extracted files.

Both give the same English image.

## How to patch

### With xdelta (easiest)

1. You need the retail dump **7 (Seven) - Molmorth no Kiheitai (Japan) (v2.00).iso**: 3,846,078,464 bytes, MD5 `4d1e1480c94017a9705978c6f9ded527`. This repo does not include the game.
2. Unzip `Seven-English-Patch-v1.0-xdelta.zip` and apply `seven_en.xdelta` to the ISO with [Delta Patcher](https://github.com/marco-calautti/DeltaPatcher) or [xdelta3](https://github.com/jmacd/xdelta-gpl/releases). From a command prompt:

   ```
   xdelta3 -d -s "7 (Seven) - Molmorth no Kiheitai (Japan) (v2.00).iso" seven_en.xdelta "Seven (English).iso"
   ```

   Delta Patcher can patch the ISO in place, so copy your dump first if you want to keep the Japanese version.

The xdelta only works on that exact dump. If your image has a different MD5, use the Python patcher below.

### With the Python patcher

1. You need your own disc image of the Japanese game: **7 (Seven) - Molmorth no Kiheitai (Japan) (v2.00).iso** (SLPS-25025). This repo does not include the game. A folder with the extracted disc files works too.
2. Install [Python](https://www.python.org/) 3.8 or newer. No extra packages are needed.
3. Unzip the release and keep `seven_en.molpatch`, `seven_en.molpatch.2` to `.5` and `apply_patch.py` together in one folder.
4. Open a terminal in that folder and run:

   ```
   python apply_patch.py seven_en.molpatch "7 (Seven) - Molmorth no Kiheitai (Japan) (v2.00).iso" "Seven (English).iso"
   ```

   On Windows, use `py` instead of `python` if `python` isn't found. Patching takes about a minute and needs about 1.8 GB of free space.

The patcher checks every file of your image against the original before it starts, so a different version or a modified image is refused with a message. Your original is never changed. The new image is about 1.8 GB, smaller than the retail dump, because the disc's padding isn't kept.

Play the new image in PCSX2 (or Batocera / RetroArch with PCSX2), or burn it to a DVD-R.

### Upscaling in PCSX2

The game's backgrounds are built from small tiles. With a hardware renderer, thin dark lines can show between the tiles, a grid that gets more obvious at higher resolutions. PCSX2's **Round Sprite** setting removes it. Either:

- in PCSX2, right-click the game > Properties > Graphics > Upscaling Fixes, tick **Manual Hardware Fixes** and set **Round Sprite** to **Full**, or
- copy [`SLPS-25025_21F7F876.ini`](patches/SLPS-25025_21F7F876.ini) (also in the release zip) into PCSX2's `gamesettings` folder (on Batocera: `\\BATOCERA\share\system\configs\PCSX2\gamesettings`). It only applies to the patched game.

The software renderer has no grid at all, but it can't upscale.

Patched image: CRC32 `94C576D0`, MD5 `2ca1611c25df626020ef861e586beb3a`.

## What's translated

- **Story:** all story and event dialogue, with speaker names and the player's chosen name.
- **Menus:** every menu, the Reference help pages, the SELECT help balloons, and all item, enemy, class and place names.
- **Battles:** rule pages, battle messages and the result cards.
- **Screens:** the calendar, records and history, and the member, formation and enemy-info panels.
- **Hand-drawn labels:** the title subtitle, menu planks, table headers and field labels, redrawn in a matching style.
- **Movies:** the opening movie's captions are redrawn in English, and every movie has English subtitles (on by default, in Options).
- **Ending:** the staff names in the credits movie are romanized, from the published staff lists on MobyGames, raido.moe and VGMdb. The role titles were already in English.
- **Almesera Chronicles:** the whole mode, from the intro and the throne room to expeditions, the Event List, the Hall of Fame, Trial Mode and the year-end screens.
- **Name entry:** opens on an ABC page, and typed names show in the normal dialogue font.

## Engine fixes

- The Japanese line-break check could hang the game on some English lines, so it's turned off.
- English text is word-wrapped and split into pages to fit the dialogue box, and item descriptions wrap too.

## Testing

- The whole script, about 5,200 unique lines, was proofread line by line against the Japanese. Names and terms were checked for consistency across the dialogue, menus and Reference.
- The main story was played in PCSX2 from the opening to the ending, including every story scene, the movie subtitles, the battle screens and the Reference pages.
- Almesera Chronicles was played through recruiting, expeditions, battles, the year-end Day of Blessing, retirements, the Event List, the Hall of Fame, Trial Mode, the records and the rating screens.
- The ending was played through with the romanized credits.

The patch hasn't been tried on a real PS2 yet. If you play it on a console, please open an issue and say how it went.

## Known issues

- Some Chronicles screens only open after many in-game years: the Veterans' Room, the Nursery, the family and affinity screens, and captain succession. Their text is translated, but hasn't been seen on screen yet.
- The optional townsfolk conversations were checked from the script, and most weren't seen on screen.
- On the Formation screen, the age column has no "Age" label, and the recovery marker reads "18 s" (self) or "18 R" (row), because the comparison view's columns are very narrow.
- The big セブン title logo stays as the original art.

## Reporting problems

Please open an [issue](../../issues) with a screenshot and roughly where you were in the game. A PCSX2 savestate helps a lot.

## Support

If you'd like to support my work, you can [buy me a coffee on Ko-fi](https://ko-fi.com/waifoof). It's completely optional: everything here stays free.

## Credits

The game is © Namco / Bandai Namco. This is an unofficial fan translation, and the repo contains no game data.
