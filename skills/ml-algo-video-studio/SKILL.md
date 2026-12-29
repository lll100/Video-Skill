---
name: ml-algo-video-studio
description: >-
  End-to-end production workflow for creating cinematic, mathematically rigorous,
  voice-narrated machine learning & algorithm explainer videos (5-8 min 1080p/4K MP4)
  using Manim (Python in isolated Conda env) + Remotion (TypeScript/React + KaTeX)
  + Edge-TTS audio-driven timeline synchronization. Use this skill whenever the user
  wants to plan, script, animate, narrate, polish, or render a new episode (e.g., EP02+)
  or any visual-proof technical explainer video.
---

# ML Algorithm Explainer Video Studio (Manim + Remotion + Audio-Driven Sync)

Use this runbook to produce visually engaging, strictly rigorous, 0ms-drift narrated
algorithm explainer videos without text-heavy PPT slides or exaggerated hype.

## Prerequisites & Environment Isolation

1. **Strict Conda Isolation**: Always use the project's dedicated Conda environment
   (e.g., `V:\ml-algo-cinema\.conda`), never install packages into system Python or `base`.
2. **Windows Shell Rules**: Always invoke `npm.cmd` / `npx.cmd` instead of `npm` / `npx`
   in PowerShell to avoid `npm.ps1` execution policy blocks.
3. Read [Windows Pitfalls & Fixes](./references/windows-pitfalls-and-fixes.md) before
   writing Manim/Remotion code or running renders.

---

## End-to-End Production Workflow (6 Stages)

### Stage 1: Design the 9-Act Rigorous Visual-Proof Script
Read [Visual & Pedagogy Rules](./references/visual-and-pedagogy-rules.md) first and enforce every rule:
- **Zero hype / zero PPT text walls**: Plain, calm, causal narration; prove every mathematical
  step visually (number-line cancellation, tangent slope jump, lever-arm derivative,
  component overshoot & sign flip, dual-space contour descent, area ratios).
- **Mandatory 9-Act Continuity Arc**:
  1. Concrete problem + real numeric dataset + model hypothesis (explain every symbol)
  2. Loss function derivation (visual falsification of naive alternatives)
  3. Core mathematical mechanism visual proof (e.g., gradient / probability / margin intuition)
  4. Parameter update rule + worked numeric single-step verification
  5. Dual-space / iterative convergence + complexity comparison with closed-form or baseline
  6. Key hyperparameters & engineering practices (with formula-level causal proof)
  7. Unseen test-set evaluation metrics (visual meaning + formula breakdown)
  8. **Dedicated Full-Episode Summary Act** (4-step visual pipeline + key strengths, *before* limitations)
  9. Limitations visual proof + smooth geometric transition to the next episode (`EPxx+1`)
- **Mandatory Labeling**: Every coordinate system MUST show both axis names AND physical units;
  every displayed formula MUST have every symbol, coefficient, and operator explained in narration
  and concise pill captions.

Save the episode narration script as `scripts/<ep>_narration.json` (each cue 22–42 Chinese
characters, `voice: "zh-CN-YunyangNeural"`, `rate: "+10%"`, `fps: 30`).

### Stage 2: Build Audio & Frame-Exact Timeline (Audio-Driven Sync)
Run the reusable timeline builder inside the project Conda environment:

```powershell
V:\ml-algo-cinema\.conda\python.exe <skill_dir>/scripts/build_audio_timeline.py `
  --project V:\ml-algo-cinema `
  --script V:\ml-algo-cinema\scripts\<ep>_narration.json `
  --ep <ep>
```

Verify the output:
- Per-act audio files generated in `remotion_studio/public/audio/<ep>/act*.mp3`
- Exact timeline exported to `remotion_studio/src/data/<ep>_timeline.json`
- Confirm total duration is within target range (typically 5–8 minutes).
- *Tip*: When revising a single act, delete only `scripts/tmp_tts_<ep>/<actId>*.mp3` and rerun;
  other acts are cached and skipped automatically.

### Stage 3: Author Timeline-Synchronized Manim Visual-Proof Scenes
Write `manim_engine/scenes/<ep>_full_feature.py`:
- Load `<ep>_timeline.json` via `TimelineSync` (`sync.at_cue(key)` and `sync.finish()`) so every
  animation triggers on the exact spoken cue and each clip lasts `durationSec + 0.15s`.
- Follow the Cyber-Holographic design tokens in `manim_engine/theme.py` (`#030712` background,
  `#22D3EE` cyan, `#F472B6` magenta, `#FACC15` gold, `#34D399` emerald, `#A855F7` purple, `#F43F5E` rose).
- Keep top `0.85` Manim units clear for the Remotion chapter bar and bottom `1.0` unit clear for
  synchronized subtitles; reserve space for Remotion KaTeX formula pills.
- Always call `.clear_updaters()` on `always_redraw` mobjects before `FadeOut`.

Validate syntax and render in parallel batches (e.g., Acts 1–5 and Acts 6–9) using `-qm` (720p30)
for fast iteration or `-qh` (1080p60) for mastering, then copy MP4s to
`remotion_studio/public/manim/<ep>_full/`.

### Stage 4: Pre-Composite Visual QA on Manim Clips (Mandatory)
Before running a full Remotion render, inspect newly rendered or heavily edited Manim scenes
with `read_file` (video frame sampling) to verify:
- No clipped text at screen edges
- No axis labels overlapping curves, ellipses, or arrows
- Every coordinate plane displays both X/Y axis names and units

Fix any overlap and re-render only the affected scene(s) before compositing.

### Stage 5: Composite in Remotion with KaTeX Pills & Synced Subtitles
Create `remotion_studio/src/compositions/<EpName>.tsx` and register it in `Root.tsx`:
- Read `<ep>_timeline.json` directly for `durationInFrames` and `cueFrame(act, key)`.
- Layer order: `<HoloBackground />` → `<Series>` containing `<OffthreadVideo>` + `<Audio>` +
  `<SyncFormulaPill>` (KaTeX + concise per-symbol caption) + `<SyncSubtitleBar>` (wrapping enabled,
  never overflows) → `<ChapterBar />`.
- Run `npm.cmd run typecheck` (`tsc --noEmit`) before rendering.
- Render final MP4: `npm.cmd run build:<ep>` (ensure `remotion.config.ts` resolves `.remotion`
  via `process.cwd()`).

### Stage 6: Final Audio/Video Stream & Frame Verification
1. Verify streams with Conda `ffprobe`:
   - Video: `h264`, `1920x1080`, `30fps`
   - Audio: `aac`, `48000 Hz`, `2 channels`, duration matches `timeline.json`
2. Sample key frames across the final rendered MP4 via `read_file` to confirm KaTeX overlays,
   subtitles, and Manim visuals align cleanly with zero overlap.
