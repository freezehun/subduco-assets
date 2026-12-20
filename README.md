# Subduco Syndicate assets

Images and generated pages for the Subduco Syndicate's Star Wars Combine faction profile and recruitment ad.
The images are linked from SWC through their raw GitHub URLs, so file names under `images/` must not change.

## Contents

| Path | What it is |
|---|---|
| `images/vendor-map.jpg` | Vendor map: numbered shop markers on SWC's galaxy map |
| `images/job-*.jpg` | Emblems for the vacant positions |
| `pages/profile.html` | Faction profile, one line of inline-styled HTML, ready to paste |
| `pages/recruitment-ad.html` | Recruitment ad, same format |
| `scripts/` | The generators for all of the above |

## Rebuilding

Python 3 with Pillow, on Windows (the scripts use fonts from `C:\Windows\Fonts`).

```powershell
mkdir build
curl.exe -sL "https://www.swcombine.com/rules/the_universe/galaxy_map/galaxyMap.php?mode=high&political=0" -o build\galaxy.gif
python scripts\draw_map.py images\vendor-map.jpg build\galaxy.gif
python scripts\draw_jobs.py images
python scripts\build_profile.py pages\profile.html https://raw.githubusercontent.com/freezehun/subduco-assets/dev/images/vendor-map.jpg
```

SWC turns line breaks into `<br>`, so pages are built as a single line. Paste them in the editor's source mode.
