# Windows Production Pitfalls & Verified Fixes

Hard-won lessons debugged while building EP01 on Windows (PowerShell 5.1 + Miniconda + Node v24):

## 1. Conda Environment Isolation & PATH
- Create a project-prefix Conda environment on the data drive:
  ```powershell
  conda create -p V:\ml-algo-cinema\.conda -c conda-forge python=3.11 manim ffmpeg numpy scipy -y
  V:\ml-algo-cinema\.conda\python.exe -m pip install edge-tts
  ```
- Before invoking Manim in a shell session, prepend the Conda bin folders to `$env:PATH` so
  Manim reliably finds the isolated `ffmpeg.exe`:
  ```powershell
  $env:PATH = "V:\ml-algo-cinema\.conda;V:\ml-algo-cinema\.conda\Library\bin;V:\ml-algo-cinema\.conda\Scripts;" + $env:PATH
  ```

## 2. PowerShell Execution Policy Blocking `npm` / `npx`
- Symptom: `npm : 无法加载文件 ...\npm.ps1，因为在此系统上禁止运行脚本`.
- Fix: Always invoke `npm.cmd` and `npx.cmd` instead of `npm` and `npx`.

## 3. Manim `always_redraw` + `FadeOut` Crash
- Symptom: `ValueError: zip() argument 2 is shorter than argument 1` when calling `FadeOut` on an
  `always_redraw` mobject simultaneously with a `ValueTracker` animation.
- Fix: Call `.clear_updaters()` on every `always_redraw` mobject (or `self.remove(...)`) immediately
  before passing it to `FadeOut(...)`.

## 4. Publishing-Grade LaTeX Formulas Without Local MiKTeX
- Installing full MiKTeX (~2GB) is optional if you split responsibilities cleanly:
  - **Manim**: Render pure geometric dynamics, axes, vectors, contours, and concise Chinese labels
    (`Microsoft YaHei` via Pango `Text`).
  - **Remotion + KaTeX**: Render all complex multi-term mathematical equations via `katex`
    inside Remotion's Chromium engine (zero local TeX installation required, crisp 4K vectors,
    easy color-coding with `\color{#HEX}{...}`).

## 5. Remotion Offline Chrome Headless Shell Resolution
- Ensure browser once inside `remotion_studio`:
  ```powershell
  npx.cmd remotion browser ensure
  ```
- In `remotion.config.ts`, ALWAYS resolve `.remotion/.../chrome-headless-shell.exe` using
  `process.cwd()` — **NOT** `__dirname` (Remotion compiles the config in a temp directory, so
  `__dirname` points to the wrong path and causes Remotion to attempt re-downloading Chrome).

## 6. Preventing Label Overlaps & Subtitle Clipping
- **Top/Bottom safe margins in Manim**: Leave `UP` buff `>= 0.88` for the Remotion chapter bar and
  `DOWN` buff `>= 1.05` for bottom subtitles and formula pills.
- **Axis labels on contour/ellipse plots**: Offset X-axis labels outside the outermost ellipse/circle
  (`next_to(ax.x_axis.get_right(), DOWN, buff=0.45..0.72)`) and visually inspect frames before full render.
- **Remotion subtitles**: Never use `whiteSpace: "nowrap"` for explanatory sentences longer than
  35 Chinese characters; allow clean centered 2-line wrapping (`maxWidth: 1620`, `lineHeight: 1.42`).

## 7. Fast Iteration Workflow
- Split Manim rendering into 2 parallel terminal processes (e.g., Acts 1–5 and Acts 6–9) writing
  distinct scene MP4s to halve wall-clock time.
- When tweaking only one act's narration, delete only `scripts/tmp_tts_<ep>/<actId>*.mp3`,
  rerun `build_audio_timeline.py`, and re-render only that single Manim scene.
