# Site source

All copy lives in `content.py`. `build.py` renders the Mermaid diagrams to static SVG, writes every HTML page and copies the self-hosted IBM Plex fonts (SIL OFL 1.1, licence in `static/fonts/`). `pdf.py` builds the case study PDF from the same copy.

    python3 _src/build.py      # needs playwright with chromium, a local mermaid.min.js and @fontsource IBM Plex
    python3 _src/pdf.py

No JavaScript ships to visitors. Dark mode follows the system setting. Jekyll skips this folder because its name starts with an underscore.
