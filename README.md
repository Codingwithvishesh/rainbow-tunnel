# Rainbow Diamond Tunnel

A rainbow diamond tunnel coded in pure Python. Nested shapes shrink into a glowing color vortex.

Part of the **100 Days of Code** series by **Coding with Vishesh** (@codingwithvishesh).

## Tech
turtle + colorsys

## Setup
pip install pillow numpy imageio imageio-ffmpeg

## Run
```bash
python main.py
```

## Video (auto-saved)
When the drawing finishes, a vertical 1080x1920 (9:16) video named **rainbow_diamond_tunnel.mp4** is saved in this same folder, ready to upload as an Instagram Reel.
Recording makes the run take about a minute longer than normal. You can tune it inside `main.py`:
`recorder.start("rainbow_diamond_tunnel", every=2)` where a bigger `every` means a shorter video, and `zoom=` makes the drawing bigger or smaller.

## How it works
The turtle walks a longer line each round and turns by 59 and 121 degrees. The shapes nest inside each other while the color moves around the color wheel, so a rainbow diamond tunnel appears.

## Follow
Instagram: @codingwithvishesh
