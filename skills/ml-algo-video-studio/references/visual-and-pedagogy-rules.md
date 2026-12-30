# Visual Aesthetics & Pedagogical Standards

## 1. Narrative Tone, Plain-Language First & Anti-Hype Rules
- **Accessible yet rigorous ("先大白话讲清为什么，再落专业名词与公式")**:
  - Never dump academic jargon cold (e.g., “对数几率”, “交叉熵”, “L2正则”, “混淆矩阵”, “AUC”) without first stating the everyday intuition and *why* the previous step breaks without it.
  - Always follow the 3-beat rhythm: **Pain point / Motivation ("为什么要做这一步") → Plain intuition / Analogy ("大白话怎么理解") → Formal term & exact equation ("专业叫什么 + 公式逐项解释")**.
- **Forbidden language**: Never use clickbait, sensational, or hyperbolic phrasing such as
  “生死对决”, “算到炸机”, “封神”, “降维打击”, “魔法”, “崩盘”, “战神”.
- **Subtitle pacing**: Write natural spoken sentences (25–55 Chinese characters per cue) so
  subtitles wrap cleanly into 1–2 lines at the bottom without crowding the visual stage.

## 2. Visual-Proof First (No PPT Text Walls)
Never present walls of explanatory bullet-point cards when a geometric animation can show the
mechanism directly:
- **Falsify naive ideas visually**: e.g., move positive and negative residuals onto a number line
  to physically cancel to `0.00`; slide a tangent line across `|e|` at `e = 0` to show slope
  jumping from `-1` to `+1`.
- **Decompose formulas into physical motion**:
  - Derivative `∂J/∂w = (1/n) Σ (ŷᵢ - yᵢ)·xᵢ` → show rotating lever around pivot `b`, where
    `xᵢ` is the lever arm length.
  - Zig-zag oscillation under unscaled features → decompose step into horizontal tiny `Δw₂` and
    vertical huge overshooting `Δw₁ = -η·∂J/∂w₁` crossing the valley centerline, flipping sign
    and bouncing back.
  - Evaluation metric `R² = 1 - SSE / SST` → split screen comparing grey baseline squares (`SST`,
    predicting mean `ȳ`) against tiny golden residual squares (`SSE`, regression model).
- **Dual-space synchronization**: Whenever optimizing parameters, show Data Space (left) and
  Parameter Space contours/surface (right) updating in the exact same frame.

## 3. Strict Mathematical & Axis Completeness
1. **Every coordinate plane MUST label both axes and units**:
   - Place X-axis label near the right tip of `x_axis` (offset safely outside any ellipse/curve).
   - Place Y-axis label near the top tip of `y_axis`.
   - Always include physical units (e.g., `面积 x (百㎡)`, `价格 y (百万元)`, `面积权重 w₁ (百万/㎡)`,
     or explicitly `(无量纲)` when normalized).
2. **Every displayed formula MUST be explained term-by-term**:
   - Spoken narration must unpack every symbol, subscript, coefficient (e.g. why `1/(2n)` has `1/2`,
     why `←` and `-` appear in gradient descent, what `Xᵀ`, `(·)⁻¹`, `μ`, `σ`, `ȳ`, `e⁻ᶻ` mean).
   - Remotion `<SyncFormulaPill>` includes a concise 1-line `caption` summarizing the key symbols.

## 4. Mandatory Episode Arc (Rich Opening Context & Summary Before Limitations)
1. **Act 1 Opening Background MUST Be Rich and Substantial (~60–75s, never a 1-sentence gloss-over)** — include all 4 pillars:
   - **Historical Origin**: Who proposed the core idea, in what year, and what real scientific/engineering puzzle drove them (e.g., 1838 Verhulst population growth → 1944/1958 Berkson & Cox bioassay probability).
   - **Deep Continuity Pain Point**: Connect directly to the previous episode by visually proving *at least two* concrete failure modes of the older algorithm (not just a vague verbal claim).
   - **Real-World Industrial Scenario & Concrete Dataset**: Introduce a relatable modern production task (e.g., credit card fraud detection, medical triage, housing valuation) with real numeric examples that carry through the entire episode.
   - **Modern Relevance**: Briefly explain why this classical algorithm still matters today (its role in industry and its connection to modern deep learning).
2. **Dedicated Full Summary Act Before Limitations**:
   Before discussing algorithm limitations and previewing `EPxx+1`, ALWAYS include a dedicated
   **Full Summary Act** showing a clean 4-node visual pipeline (`Hypothesis → Loss → Optimization → Evaluation`)
   plus 3 concise core strengths so viewers leave with a complete mental model before exploring edge cases.

## 5. Cyber-Holographic Color Semantics (Synced Across Manim & Remotion)
| Semantic Role | Hex | Usage |
| :--- | :--- | :--- |
| Obsidian Background | `#030712` | Deep cinema backdrop |
| Subtle Grid | `#1E293B` | Coordinate grid / dashed baselines |
| Cyan (`CYAN_VEC`) | `#22D3EE` | Input features, slope/normal `w`, negative class, standardized trajectory |
| Magenta (`MAGENTA_POS`) | `#F472B6` | Residuals, error squares, positive class |
| Gold (`GOLD_MARGIN`) | `#FACC15` | Decision boundary, fitted line, active optimization orb/trail, SSE |
| Emerald (`EMERALD_SAFE`) | `#34D399` | Optimal convergence, valid constraints, Sigmoid, standardized circles |
| Purple (`PURPLE_BIAS`) | `#A855F7` | Intercept/bias `b`, comparison loss curves |
| Rose (`ROSE_ALARM`) | `#F43F5E` | Overshoot, outlier error square, unscaled steep ellipses, failure cases |
