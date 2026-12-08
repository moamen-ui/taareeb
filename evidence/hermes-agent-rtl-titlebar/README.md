# hermes-agent #136275: Arabic RTL titlebar reservations

Local run on macOS (Apple Silicon), Electron dev app built from main (91c99e3c), classic shell,
`display.language: ar`, mock inference backend from the repo's e2e fixtures. Measured with
`getBoundingClientRect` from a temporary Playwright spec (`repro.spec.ts.txt`, not part of the PR).

Before (main, window 1280 wide): right titlebar cluster x 1100-1220, Settings 1196-1220.
The sidebar header (right edge under RTL) put its `-webkit-app-region: drag` handle at x 1200-1280,
on top of Settings. Electron drag regions ignore z-index, so on macOS the drag region takes the clicks.

After (fix branch, window 1220 wide, two Arabic launches, same result): right cluster x 1088-1208,
Settings 1184-1208. Sidebar header reserves 1088-1220 and its drag handle sits at 960-1088.
Main header reserves 0-122 for the left cluster, drag handle at 122-170. English geometry unchanged.

The drag region is invisible, so the screenshots show layout only (tab now starts from the right in RTL).
