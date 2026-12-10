# Wallpaper recipes

Every wallpaper of this theme was made from the original background video (`_inc/background/bg_1.mp4`, by TizzyT)
with [FFmpeg](https://ffmpeg.org/). To make your own colour, start from one of these filters and change the numbers.

```
# video (same format as the original: 640x480, 60 fps, H.264 High 3.1, no sound)
ffmpeg -i bg_1.mp4 -vf "FILTER" -c:v libx264 -profile:v high -level 3.1 -preset slow -b:v 2600k -maxrate 3500k -bufsize 5200k -r 60 -g 60 -pix_fmt yuv420p -movflags +faststart -an bg_N.mp4
# still image
ffmpeg -i bg_1.png -vf "FILTER" bg_N.png
```

Two kinds of filters are used:
- **Plain colours** change the hue (`hue`) or the brightness (`lutyuv`) of the original blue.
- **Gradients** turn the video into grey levels, then colour each pixel with a mix of a *top* colour and a *bottom*
  colour depending on its height (`geq`, in RGB). In `pow(Y/H,E)`, a smaller `E` makes the bottom colour start higher.
  The `/72` divides by the average grey level of the video, so that the base colours come out as written.

| File | Wallpaper | Filter |
|---|---|---|
| `bg_2` | Dark Blue | `lutyuv=y=val*0.38:u=128+(val-128)*0.85:v=128+(val-128)*0.85` |
| `bg_3` | Dark Red | `hue=h=135,lutyuv=y=val*0.66` |
| `bg_4` | Orange | `hue=h=165` |
| `bg_5` | Gold | `hue=h=190:s=1.1` |
| `bg_6` | Green | `hue=h=-105` |
| `bg_7` | Purple | `hue=h=50` |
| `bg_8` | Pink | `hue=h=95` |
| `bg_9` | Grey | `hue=s=0` |
| `bg_10` | Light Blue | `lutyuv=y=val*1.12+6` |
| `bg_24` | White | `format=gray,format=gbrp,geq=r='clip(255-(255-p(X,Y)/72*(212+(170-212)*pow(Y/H,0.9)))*0.55,0,255)':g='clip(255-(255-p(X,Y)/72*(216+(176-216)*pow(Y/H,0.9)))*0.55,0,255)':b='clip(255-(255-p(X,Y)/72*(226+(192-226)*pow(Y/H,0.9)))*0.55,0,255)',format=yuv420p` |
| `bg_12` | Ocean | `geq=lum='clip(lum(X,Y)*(1.85-1.78*pow(Y/H,0.85))+48*pow(1-Y/H,2),0,255)':cb='clip(128+(cb(X,Y)-128)*(0.72+0.05*Y/H),0,255)':cr='clip(128+(cr(X,Y)-128)*(1-0.25*Y/H)-30*pow(1-Y/H,1.5),0,255)'` (luminance and colour changed with the height, no grey step) |
| `bg_14` | Chocolate | `format=gray,format=gbrp,geq=r='clip(p(X,Y)/72*(170+(40-170)*pow(Y/H,0.9)),0,255)':g='clip(p(X,Y)/72*(105+(16-105)*pow(Y/H,0.9)),0,255)':b='clip(p(X,Y)/72*(50+(4-50)*pow(Y/H,0.9)),0,255)',format=yuv420p` |
| `bg_15` | Lava | `format=gray,format=gbrp,geq=r='clip(p(X,Y)/72*(225+(175-225)*pow(Y/H,0.8)),0,255)':g='clip(p(X,Y)/72*(125+(8-125)*pow(Y/H,0.8)),0,255)':b='clip(p(X,Y)/72*(0+(0-0)*pow(Y/H,0.8)),0,255)',format=yuv420p` |
| `bg_16` | Meadow | `format=gray,format=gbrp,geq=r='clip(p(X,Y)/72*(255+(35-255)*pow(Y/H,0.9)),0,255)':g='clip(p(X,Y)/72*(235+(115-235)*pow(Y/H,0.9)),0,255)':b='clip(p(X,Y)/72*(30+(30-30)*pow(Y/H,0.9)),0,255)',format=yuv420p` |
| `bg_17` | Love | `format=gray,format=gbrp,geq=r='clip(p(X,Y)/72*(255+(150-255)*pow(Y/H,0.9)),0,255)':g='clip(p(X,Y)/72*(150+(10-150)*pow(Y/H,0.9)),0,255)':b='clip(p(X,Y)/72*(200+(40-200)*pow(Y/H,0.9)),0,255)',format=yuv420p` |
| `bg_19` | Dusk | `format=gray,format=gbrp,geq=r='clip(p(X,Y)/72*(240+(60-240)*pow(Y/H,0.9)),0,255)':g='clip(p(X,Y)/72*(150+(20-150)*pow(Y/H,0.9)),0,255)':b='clip(p(X,Y)/72*(30+(90-30)*pow(Y/H,0.9)),0,255)',format=yuv420p` |
| `bg_20` | Northern Lights | `format=gray,format=gbrp,geq=r='clip(p(X,Y)/72*(40+(10-40)*pow(Y/H,0.9)),0,255)':g='clip(p(X,Y)/72*(200+(20-200)*pow(Y/H,0.9)),0,255)':b='clip(p(X,Y)/72*(120+(70-120)*pow(Y/H,0.9)),0,255)',format=yuv420p` |
| `bg_21` | Forest | `format=gray,format=gbrp,geq=r='clip(p(X,Y)/72*(175+(0-175)*pow(Y/H,0.6)),0,255)':g='clip(p(X,Y)/72*(240+(22-240)*pow(Y/H,0.6)),0,255)':b='clip(p(X,Y)/72*(95+(4-95)*pow(Y/H,0.6)),0,255)',format=yuv420p` |
| `bg_22` | Galaxy | `format=gray,format=gbrp,geq=r='clip(p(X,Y)/72*(200+(0-200)*pow(Y/H,0.6)),0,255)':g='clip(p(X,Y)/72*(135+(0-135)*pow(Y/H,0.6)),0,255)':b='clip(p(X,Y)/72*(255+(0-255)*pow(Y/H,0.6)),0,255)',format=yuv420p` |
| `bg_23` | Neon | `format=gray,format=gbrp,geq=r='clip(p(X,Y)/72*(255+(20-255)*pow(Y/H,1.0)),0,255)':g='clip(p(X,Y)/72*(40+(60-40)*pow(Y/H,1.0)),0,255)':b='clip(p(X,Y)/72*(180+(255-180)*pow(Y/H,1.0)),0,255)',format=yuv420p` |

In the `geq` filters, the comma inside `pow(Y/H\,E)` must be escaped (`\,`) on the FFmpeg command line;
it is shown here without the backslash.

## Screen formats

`gen_ratio.py` makes the layout files of a new screen format from the 4:3 ones (Python 3):

```
python3 tools/gen_ratio.py . 16-10 16/10
```

Then add the new format to the `aspect-ratio` lists in `theme.xml`, `_inc/layouts/vertical.xml`,
`_inc/gamelist/psp.xml` and `_inc/gamelist/psp-vertical.xml`. `python3 tools/gen_ratio.py . --check` regenerates the
original 16:9 files into `/tmp/gencheck` to compare them with the originals.
