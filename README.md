# redwane-stdy.github.io

Source of my personal website: **https://redwane-stdy.github.io**

A single static page (HTML and CSS, no JavaScript, no trackers) that links to my selected projects, my GitHub and
my LinkedIn.

## Design

A hand-drawn pastel landscape opens the page. The far mountain ridge is a small time series: the solid line is the
"history", the dashed line after the marker is a "forecast", and the pale band around it is its uncertainty, which
widens with the horizon. The clouds drift and the sparkles twinkle with CSS only, and both stop when the system asks
for reduced motion.

- Headings: [Abhaya Libre](https://github.com/mooniak/abhaya-libre-font); body: [Libre Franklin](https://github.com/googlefonts/Libre-Franklin).
  Both are self-hosted in `fonts/` under the SIL Open Font License (licence files included), so the page makes no
  request to a third party.
- The illustration is original SVG drawn for this site.

## Rebuild

`index.html` is generated from `tools/template.html` by `tools/build.py`, which computes the ridge (seasonality,
trend, AR(1) noise, then a forecast with a widening band):

```bash
python3 tools/build.py index.html
```
