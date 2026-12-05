# Opening the Power BI report

`AdelaideStation20Minutes.pbip` is a Power BI Project: the report (`AdelaideStation20Minutes.Report`, PBIR format) and the semantic model (`AdelaideStation20Minutes.SemanticModel`, TMDL) saved as text, so the repo can show every change. Power BI Desktop opens it like a `.pbix`.

## What you need

- Power BI Desktop for Windows, a recent version (2026). If Desktop is older than about mid 2025, turn on **File, Options and settings, Options, Preview features, Power BI Project (.pbip) save option** and **Store reports using enhanced metadata format (PBIR)**, then restart Desktop.
- The repo folder on the Windows machine.

## Open it

1. In Windows, open File Explorer and go to the repo's `powerbi` folder.
2. Double-click `AdelaideStation20Minutes.pbip`, or in Desktop: **File, Open report, Browse reports**, file type *Power BI project files (\*.pbip)*.
3. The visuals are empty the first time. Select **Refresh** on the Home ribbon.
   - By default the data is read from the repo's public copy on GitHub (`DataFolder` is `https://raw.githubusercontent.com/cjmuldoon/plotlay-adelaide-station-20-minutes/main/data/`). If Desktop asks how to connect, choose **Anonymous** and **Connect**.
   - To read the files on disk instead: **Home, Transform data, Edit parameters**, set `DataFolder` to the full path of the repo's `data` folder **ending with a backslash**, then **OK** and **Apply changes**.
   - If Desktop warns about privacy levels, choose **Ignore privacy levels** for this file (all sources are public open data) or set them to Public.
4. Check the numbers (below).

If the report was updated while open, close Power BI and reopen the .pbip rather than using Apply external changes.

## Check the numbers after Refresh

After **Refresh**:

| Page | Card | Should read |
|---|---|---|
| Four walkers | Young adult, km² | 4.25 |
| Four walkers | Wheelchair, km² | 1.36 |
| Steps, hills and lights | Young adult, all three, km² | 3.39 |

On **Four walkers**, the young adult tops the bar chart and the manual wheelchair is last.

## The map

- **Shape Map** (Four walkers page). The custom map is saved inside the report, a copy of `data/geometry/walkers.topojson` keyed by walker, so the walks draw on open, shaded by area. The walks overlap (each slower walker's sits inside the faster ones'); the map draws the largest first. The saved file also carries context: ABS suburbs round the station in a pale ground tone, with the River Torrens as the map's pale blue background.
- If the map shows the United States instead: select the map, **Format visual**, **Visual**, **Map settings**, **Map type: Custom map**, **Add map type**, and choose `..\data\geometry\walkers.topojson`. If the Shape Map is not in the Visualizations pane, turn it on in **File, Options and settings, Options, Preview features, Shape map visual** and restart Desktop.
- If the Shape Map comes up empty after opening, drag the fields back: Location `Walkers[walker]`, Color saturation `[Area reached]`.

## What the numbers are

Twenty minutes from the main entrance of Adelaide Railway Station along the OpenStreetMap streets and paths, at typical speeds from published studies. Modelled, not measured.
