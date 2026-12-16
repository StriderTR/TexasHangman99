# Texas Hangman 99

A family-friendly word-guessing game set in a small Old West town, for the Texas Instruments TI-99/4A.

<p align="center"><img src="https://stridertr.github.io/ClassicGeekSoftware/texas-hangman.jpg" alt="Texas Hangman 99 screenshot"></p>

## Download

**[Get the latest release](https://github.com/StriderTR/TexasHangman99/releases/latest)**

Please see the PDF manual for detailed instructions.

## Features

- Four difficulty levels with 1,024 family-friendly words
- Title screen with a swinging noose, drifting clouds and an audience of silhouettes
- Music, sound effects and a built-in help screen

## Requirements

- A Texas Instruments TI-99/4A
- **32K memory expansion** (a PicoPEB provides this)
- A Pico9918 or other F18A-compatible video chip
- A loader that can load a 32K banked cartridge image, such as a PicoPEB or FinalGROM99

The game is `TexasHangman8.bin`. Keep the `8` at the end of the file name.

## How to play

Press 1-4 on the title screen to choose a level, then guess the word one letter at a time. You lose on the 8th miss.

| Level | Word length |
|---|---|
| 1. Easy | 4-5 letters |
| 2. Medium | 5-6 letters |
| 3. Hard | 6-7 letters |
| 4. Advanced | 7-8 letters |

## Controls

| Key | Action |
|---|---|
| A-Z | Guess a letter |
| 1-4 | Choose a level |
| 5 | Exit game (title screen) or main menu (level screen after a game) |
| 1 / 2 / 3 | After a game: play again / main menu / exit |
| FCTN+7 | Help screen |
| ENTER | Leave the help screen |

## Building from source

You need Python 3 with Pillow. From the project folder, run:

```
python3 tools/build.py
```

The build generates the art, word and music data, assembles the program and writes the cartridge ROM.

| File or folder | Contents |
|---|---|
| `src/main.a99` | The game |
| `src/boot.a99` | Cartridge header, boot and RAM loader |
| `src/equ.a99` | Shared definitions |
| `tools/` | Build script, assembler, test emulator, art, words and music |

The word lists are plain text in `tools/words.py`, so you can edit them and rebuild.

## Changes

- **v1.1:** After you quit, the TI master menu now lists your loader (FinalGROM 99 or PicoPEB) and this game again, as it did before the first run. The game now switches back to the first ROM bank just before it quits. Nothing else changed.

## Credits

Created by Claude (Claude Sonnet 5.5) for **The Classic Geek**, 2026.

Visit [The Classic Geek blog](https://theclassicgeek.blogspot.com) and the [Software Repository](https://stridertr.github.io/ClassicGeekSoftware/).

## License

Texas Hangman 99 is 100% free and open source. It may be copied and shared freely. Please do not sell it.
