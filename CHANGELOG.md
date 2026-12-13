# Changelog

## v1.0 (first release)

Based on es-theme-xmb-fcamod by jovemlcxx, main branch of 2026-11-08.

### Added
- Status bar drawn by the theme: battery level and icon, Wi-Fi, clock. Option *Status Bar*: Left or Centered Clock
  (Batocera, Knulli and ROCKNIX; see the README for ArkOS-type systems).
- Animated wallpapers (60 fps), made from the original background video:
  Light Blue, Dark Blue, Dark Red, Orange, Gold, Green, Purple, Pink, Grey, White,
  and the gradients Ocean, Chocolate, Lava, Meadow, Love, Dusk, Northern Lights, Forest, Galaxy, Neon.
- *Black* icon style (black icons, text, line, status bar and footer) for light wallpapers.
- Screen formats 5:4, 3:2, 16:10 and 5:3, generated from the 4:3 layout with `tools/gen_ratio.py`
  (same rules as the original 16:9 / 21:9 files, checked by regenerating them).
- New *Tools* system icon.

### Changed
- Launch sound shortened from 2.6 s to 1.4 s with a fade-out, so the frontend does not cut it.
- *Aspect Ratio* is now the last option of the theme menu.
- 16:9 and 21:9 are no longer marked "beta" (checked in simulation).

### Fixed
- Footer: on wide screens the button texts touched their icons (16:9, 21:9 and the new wide formats).
- EmulationStation-fcamod (ArkOS, dArkOS...): the status bar and the hiding of the frontend clock are limited to the
  Batocera-family EmulationStation (Batocera, Knulli, ROCKNIX), so ArkOS-type systems keep their clock.

### Tools
- `tools/gen_ratio.py`: ratio given as 3/2, 3:2 or 1.5 (no code evaluation), help message, reminder of the lists to update.
- `tools/README.md`: FFmpeg recipe of every wallpaper.

### Removed
- Flat White and Flat Black icon styles.
