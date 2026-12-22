# element-plus/element-plus#25210: el-scrollbar drag in RTL

Chrome, playground on `dev`, a 400px `el-scrollbar` with 20 items, LTR above and RTL below. Each screenshot is taken after dragging the thumb 100px toward the end, resetting, then clicking the far end of the track.

- `before-rtl-drag.png`: without the fix. The RTL bar stays at the start (drag gave `scrollLeft = 0`, track click gave `-78` of `-1990`).
- `after-rtl-drag.png`: with the fix. RTL mirrors LTR (drag `-600`, track click `-1990`).
