# 7 (Seven) – The Cavalry of Molmorth · English translation patch (v1.0)

Game: *7 (Seven) ~Molmorth no Kiheitai~* (PS2, Japan, SLPS-25025, v2.00), including its unlockable Almesera Chronicles mode.

## What you need
- Your own dump of the game: `7 (Seven) - Molmorth no Kiheitai (Japan) (v2.00).iso`. A folder with the extracted
  disc files works too.
- Python 3.8 or newer (python.org). No extra packages are needed.
- `seven_en.molpatch`, `seven_en.molpatch.2` to `seven_en.molpatch.5` and `apply_patch.py`, all kept in the same folder (the patch is split into five parts; the script joins them).
- About 1.8 GB of free disk space.

## How to apply
There are two ways. Both give the same image (MD5 `2ca1611c25df626020ef861e586beb3a`).

### xdelta (Delta Patcher or xdelta3)
Apply `seven_en.xdelta` to the retail dump. It needs this exact image:
`7 (Seven) - Molmorth no Kiheitai (Japan) (v2.00).iso`, 3,846,078,464 bytes, MD5 `4d1e1480c94017a9705978c6f9ded527`.
With xdelta3: `xdelta3 -d -s "7 (Seven) - Molmorth no Kiheitai (Japan) (v2.00).iso" seven_en.xdelta "Seven (English).iso"`.
Delta Patcher can patch the original file in place, so keep a copy of your dump if you want the Japanese version.

### Python patcher (molpatch)
Works on any dump of the v2.00 disc, or on a folder of extracted disc files.
```
python apply_patch.py seven_en.molpatch "7 (Seven) - Molmorth no Kiheitai (Japan) (v2.00).iso" "Seven (English).iso"
```
On Windows, open a Command Prompt in the patch folder and use `py` instead of `python` if `python` isn't found.
Patching takes about a minute.

The patcher checks every file of your dump against the expected original. It stops with a message if your dump is
a different version or has been modified. It then writes a new image and leaves your original untouched. The new
image is smaller than the retail one (about 1.8 GB), because the retail dump's padding is not kept. It runs in PCSX2
and can be burned to a DVD-R.

## Upscaling (PCSX2 hardware renderers)
The backgrounds are built from tiles, and an upscaled hardware renderer can show a grid of thin dark lines between
them. Set Round Sprite to Full (game Properties > Graphics > Upscaling Fixes, with Manual Hardware Fixes ticked), or
copy `SLPS-25025_21F7F876.ini` from this zip into PCSX2's `gamesettings` folder
(on Batocera: `\\BATOCERA\share\system\configs\PCSX2\gamesettings`).

## What is translated
- All story and event dialogue, including speaker names and the player-name insertion.
- The name entry screen opens on an ABC page, and typed names show in the normal dialogue font.
- Menus, the Reference (help) pages, the SELECT help balloons and the item/enemy/class/location names.
- Rule pages, battle messages and result cards ("Victory!! / … has been defeated!", "Lost the Battle", …).
- The calendar, the record/history screens and the member, formation and enemy-info panels.
- Hand-drawn UI labels (title subtitle, menu planks, table headers, field labels), redrawn in a matching style.
- The opening movie captions and the movie subtitles. Subtitles are On by default (Options).

## Engine fixes included
- The Japanese line-break rule check could hang the game on some English lines. It is disabled.
- English text is word-wrapped and paginated to fit the dialogue box. Item descriptions are wrapped as well.

## Testing
- The whole script (about 5,200 unique lines) was proofread line by line against the Japanese, and names and terms
  were checked for consistency across dialogue, menus and the Reference.
- The main story was played in PCSX2 from the opening to the ending: every story scene, the movie subtitles, the
  battle screens and the Reference pages. Optional "roam" conversations were checked from the script.
- Almesera Chronicles was played through its intro, the hub and menus, recruiting, expeditions, battles, the year-end
  Day of Blessing, retirements, the Event List, the Hall of Fame, Trial Mode, records and the rating screens.
- The ending was played through in PCSX2: the credits show the romanized staff names on every card.

## Known issues
- Some Chronicles screens only open after many in-game years: the Veterans' Room, the Nursery, family and affinity
  screens, and captain succession. Their text is translated, but it has not been seen on screen yet.
- On the Formation screen the age is shown without the word "Age", and the recovery marker reads "18 s" (self) or
  "18 R" (row). This is because the side-by-side comparison view has very narrow columns.
- The big "セブン" title logo is kept as stylised art.
- Please report anything that looks wrong with a screenshot and, if you can, a savestate.

## Ending credits
The staff names in the ending movie are shown in romanized form (given name first, Hepburn without long-vowel
marks), taken from the published staff lists on MobyGames, raido.moe and VGMdb. The role titles were already in
English in the original.

## Credits
The translation, tools and patch were made with Claude (Anthropic) for this project. The game itself is © Namco / Bandai Namco.
