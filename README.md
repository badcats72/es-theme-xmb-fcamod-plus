# es-theme-xmb-fcamod-plus

![Platform](https://img.shields.io/badge/Platform-EmulationStation-8A2BE2?style=flat-square) ![License](https://img.shields.io/badge/License-CC_BY--NC--SA_4.0-lightgrey?style=flat-square)

A PSP / PS3 **XMB** theme for EmulationStation handhelds.

> **This theme is not mine.** It is [**es-theme-xmb-fcamod** by Lucas Dias (jovemlcxx)](https://github.com/jovemlcxx/es-theme-xmb-fcamod),
> which I improved for my own consoles **with the help of AI** (Anthropic's Claude). All the base work (layout,
> game list, icons, sounds) is his: please visit and support [his project](https://github.com/jovemlcxx/es-theme-xmb-fcamod).

This version adds a status bar, 21 animated wallpapers (plain colours and PS3-style gradients), a black icon style,
more screen formats and a few fixes for small screens.

<p align="center">
  <img src="images/ocean.png" width="49%" alt="System view, Ocean wallpaper"> <img src="images/ocean-gamelist.png" width="49%" alt="Game list, Ocean wallpaper">
</p>

[Screenshots](#screenshots) · [What's new](#whats-new) · [Install](#install) · [Options](#options) · [Wallpapers](#wallpapers) · [Compatibility](#compatibility) · [Known limitations](#known-limitations) · [Credits](#credits-and-license)

## Screenshots

Taken on an Anbernic RG34XX-SP (Knulli, 720x480, 3:2 format).

**Gradient wallpapers:** Lava, Neon, Meadow, Chocolate and Love.

<p align="center">
  <img src="images/lava.png" width="32%" alt="Lava"> <img src="images/neon.png" width="32%" alt="Neon"> <img src="images/meadow.png" width="32%" alt="Meadow"><br>
  <img src="images/chocolate.png" width="32%" alt="Chocolate"> <img src="images/love.png" width="32%" alt="Love">
</p>

**Black icon style** on the White wallpaper (system view and game list):

<p align="center">
  <img src="images/white-black.png" width="49%" alt="Black icon style, White wallpaper"> <img src="images/white-black-list.png" width="49%" alt="Black icon style, game list">
</p>

## What's new

Compared with the original theme (main branch of 2026-11-08):

- **Status bar** drawn by the theme, the same on every system: battery level, battery icon, Wi-Fi and clock.
  Two layouts: *Left* (battery and Wi-Fi on the left, clock on the right) or *Centered clock*.
- **21 animated wallpapers** (60 fps, from the original background video):
  - colours: Blue, Light Blue, Dark Blue, Dark Red, Orange, Gold, Green, Purple, Pink, Grey, White;
  - gradients (light at the top, dark at the bottom, like the PS3): Ocean, Chocolate, Lava, Meadow, Love,
    Dusk, Northern Lights, Forest, Galaxy, Neon.
- **Black icon style**: black icons, text, line, status bar and footer, for light wallpapers such as White.
- **8 screen formats**: 4:3, 1:1, 5:4, 3:2, 16:10, 5:3, 16:9 and 21:9 (5:4, 3:2, 16:10 and 5:3 are new).
- **Footer fix on wide screens**: the button texts no longer touch their icons in 16:9 and 21:9.
- **Shorter launch sound** (1.4 s instead of 2.6 s), so it is not cut by the launch animation.
- New **Tools** system icon.
- Removed: the Flat White / Flat Black icon styles (replaced by PSP and Black).

## Install

1. Download the theme ZIP (`es-theme-xmb-fcamod-plus-v….zip`, not "Source code") from the [latest release](https://github.com/badcats72/es-theme-xmb-fcamod-plus/releases/latest)
   and unzip it. You get a folder named `es-theme-xmb-fcamod-plus`.
2. Copy the `es-theme-xmb-fcamod-plus` folder to the themes folder of your device:

   | System | Themes folder |
   |---|---|
   | ROCKNIX | `/storage/roms/themes/` |
   | Knulli, Batocera | `/userdata/themes/` |
   | ArkOS, dArkOS and clones | `/roms/themes/` |

3. **START → UI Settings → Theme → es-theme-xmb-fcamod-plus**. The options are in **UI Settings → Theme Configuration**.
4. Recommended: **UI Settings → Game Launch Transition → Slide**. With the *Instant* transition the frontend
   cuts the launch sound right away.

Leave the frontend's **Gamelist View Style** on **automatic**: other values replace the theme's game list.

## Options

| Option | Choices (default first) | Notes |
|---|---|---|
| **Wallpaper** | Blue, Light Blue, Dark Blue, Dark Red, Orange, Gold, Green, Purple, Pink, Grey, White, Ocean, Chocolate, Lava, Meadow, Love, Dusk, Northern Lights, Forest, Galaxy, Neon | Animated video + still image for each. |
| **Icon Style** | PSP (white) / Black | Black is made for light wallpapers (White, Meadow, Light Blue...). |
| **Background Video** | Enabled / Disabled | Disable it on slow devices: the still image is used. |
| **System Layout** | Horizontal (XMB) / Vertical | The game list follows it. |
| **Color Scheme** | Dark / Light | Settings menu and on-screen keyboard. Use Light with the Black style. |
| **Status Bar** | Left / Centered clock | |
| **Button Icons** | Nintendo / Xbox, PlayStation | |
| **Footer Buttons** | Enabled / Disabled | |
| **Confirm Button (A/B)** | A / B | Use B if A and B are swapped on your system. |
| **Aspect Ratio** | 4:3 / 1:1 / 5:4 / 3:2 / 16:10 / 5:3 / 16:9 / 21:9 | Pick your screen's format (last option of the menu). |

Common screens: 640x480 = 4:3 · 480x320 = 3:2 · 720x720 = 1:1 · 1280x800 = 16:10 · 800x480 = 5:3 · 1280x720 / 1920x1080 = 16:9.

## Wallpapers

Each wallpaper is a pair of files in `_inc/background/`: `bg_<number>.mp4` (the animation) and `bg_<number>.png`
(the still image shown while the video loads or when videos are disabled). To use your own picture, replace both
files of one wallpaper with yours (same names, 640x480 or the size of your screen, MP4 H.264 for the video).

The colour and gradient versions were made from the original video with FFmpeg; the recipe of each one is in
[`tools/README.md`](tools/README.md) (with the script used for the screen formats) so you can make your own colours.

## Compatibility

| System | Device | Result |
|---|---|---|
| ROCKNIX | Anbernic RG351P (480x320, 3:2) | ✅ tested on the device |
| Knulli | Anbernic RG34XX-SP (720x480, 3:2) | ✅ tested on the device |
| Batocera | | same EmulationStation family as Knulli, should work, not tested |
| ArkOS, dArkOS and clones (EmulationStation-fcamod) | R36S... | should work, **without the status bar** (see below), not tested |

**Status bar:** it uses elements that only the Batocera-family EmulationStation has (Batocera, Knulli, ROCKNIX).
On EmulationStation-fcamod (ArkOS, dArkOS...) the theme detects it, leaves the status bar out and keeps the frontend's
own clock, as in the original theme.

**Screen formats:** the 3:2 and 4:3 layouts were tested on the real screens above. 1:1, 5:4, 16:10, 5:3, 16:9 and
21:9 were checked **in simulation only** (EmulationStation running in a window of that format on a 3:2 device), not on a real screen of
that format. Feedback from owners of such screens is welcome: please [open an issue](../../issues).

## Troubleshooting

| Problem | What to do |
|---|---|
| The theme is not in the theme list | `theme.xml` must be directly inside `themes/es-theme-xmb-fcamod-plus/`, not one folder deeper (check after unzipping). Restart EmulationStation or the device after copying. |
| Two clocks, or no battery / Wi-Fi at the top | On ArkOS-type systems there is no theme status bar (see [Compatibility](#compatibility)); turn the frontend clock on or off in its UI settings. On Batocera, Knulli and ROCKNIX the theme hides the frontend clock itself. |
| Menus are slow, or the background stays black or stutters | **Theme Configuration → Background Video → Disabled**: the still image of the wallpaper is used instead. Recommended on devices with 1 GB of RAM or less. |
| The launch sound is cut | **UI Settings → Game Launch Transition → Slide** (with *Instant* the frontend stops the sound right away). |
| Text or icons go off the screen, or look squeezed | **Theme Configuration → Aspect Ratio**: pick your screen's format (see the list under [Options](#options)). |
| Black text is hard to read | The *Black* icon style is made for light wallpapers (White, Light Blue, Meadow...). With a dark wallpaper, use *PSP (white)*. For light menus too: **Color Scheme → Light**. |
| The game list is a plain text list | Set the frontend's **Gamelist View Style** back to **automatic**. |
| A and B do the wrong thing | **Theme Configuration → Confirm Button (A/B)** only changes the icons shown; swap the buttons themselves in your system's controller settings. |
| A theme option or wallpaper has no effect | Some frontends apply theme options only after going back to the system list or restarting EmulationStation. |
| Not enough space on the SD card | The theme takes about 145 MB, mostly the 21 wallpaper videos (about 5 MB each). You can delete the `_inc/background/bg_<number>.mp4` files of the wallpapers you never use (keep the `.png` files and `bg_1.mp4`, the default); do not select those wallpapers afterwards, or set **Background Video** to **Disabled** if you do. |

If something else looks wrong, please [open an issue](../../issues) with your device, system and version, and a photo or screenshot.

## Known limitations

- No Bluetooth indicator: the frontend offers no theme element for it.
- The centered clock is centered for a 24-hour time ("21:11"); a 12-hour time is slightly off-center.
- Vertical layout in 16:9: when the selected system is far down the list, an icon can peek under the status bar.
- The limitations of the original theme apply (see its [README](https://github.com/jovemlcxx/es-theme-xmb-fcamod#known-limitations)).

## Credits and license

This theme is a modified version of **[es-theme-xmb-fcamod](https://github.com/jovemlcxx/es-theme-xmb-fcamod)
by Lucas Dias (jovemlcxx)** (main branch of 2026-11-08), presented in his post
[XMB PS3/PSP UI on R36S](https://www.reddit.com/r/R36S/comments/1twwaxs/update_xmb_ps3psp_ui_on_r36s/)
(Reddit [u/jovemlcxx](https://www.reddit.com/user/jovemlcxx/)). All the credit for the base theme goes to him:
layout, game list, icons, sounds and fonts. If you like the XMB look, support his work on [Ko-fi](https://ko-fi.com/jovemlcxx).

"fcamod" is the name of the EmulationStation version the theme is made for (EmulationStation-fcamod, from
Batocera's EmulationStation); "plus" marks this extended version.

**License:** [CC BY-NC-SA 4.0](LICENSE), like the original theme. You may share and adapt it with credit, under the
same license. Selling it, alone or bundled with devices, SD cards or images, is not allowed.

Credits of the original theme, kept here:
- [anthonycaccese/xmb-menu-es-de](https://github.com/anthonycaccese/xmb-menu-es-de) (CC BY-NC-SA 2.0): base project of the original theme.
- [RetroArch Assets](https://github.com/libretro/retroarch-assets) (CC BY 4.0): system and media icons.
- [EmulationStation-fcamod](https://github.com/christianhaitian/EmulationStation-fcamod) (MIT): button icons.
- **TizzyT**: animated background ([original video](https://youtu.be/69RqDjCYiek)); the colour and gradient wallpapers are derived from it.
- *FOT-NewRodin Pro* fonts: property of Fontworks Inc., not covered by this license.

Changes made in this version: see [What's new](#whats-new) and [CHANGELOG](CHANGELOG.md).
