# Video-Skill

基于 **Manim (Python / 独立 Conda 环境) + Remotion (TypeScript / React + KaTeX) + Edge-TTS（音频驱动时间轴）** 的硬核算法与技术科普视频制作 Agent Skill 仓库。

由《经典机器学习可视化系列》EP01 实战打磨沉淀而成，专注解决**“视觉高级感、音画 0ms 同步、公式与几何深度联动、去浮夸修辞、零文字堆砌”**五大核心痛点。

---

## 目录结构

```text
Video-Skill/
├── README.md
└── skills/
    └── ml-algo-video-studio/
        ├── SKILL.md                              # 核心 6 阶段端到端生产 SOP
        ├── references/
        │   ├── visual-and-pedagogy-rules.md      # 赛博全息视觉规范与教学铁律
        │   └── windows-pitfalls-and-fixes.md     # Windows (Conda/Manim/Remotion) 实战避坑手册
        ├── scripts/
        │   └── build_audio_timeline.py           # 通用 Audio-Driven 配音与帧级时间轴构建脚本
        └── examples/
            ├── ep01_narration.example.json       # EP01 完整 9 幕配音剧本参考范例
            └── manim_theme.py                    # Manim 赛博全息主题与辉光画笔参考范例
```

---

## 核心方法论亮点

1. **Audio-Driven 时间轴驱动**：先由短句剧本 JSON 合成神经网络配音（`edge-tts`），再导出毫秒/帧级 `timeline.json`，供 **Manim (`TimelineSync`)** 与 **Remotion (`<Series>` + `<SyncSubtitleBar>` + `<SyncFormulaPill>`)** 共同读取，实现 0 毫秒音画同步。
2. **以图解式（Visual Proof First）**：拒绝 PPT 式大段文字堆砌与夸张修辞，用数轴抵消、切线斜率突变、杠杆力臂、分量过冲变号、双空间同步与面积比等直观几何动画讲透数学公式。
3. **严格的教学严谨性**：
   * 所有坐标系必须标明横纵轴名称与物理单位；
   * 所有出现的公式必须逐项解释每个符号与系数的由来；
   * 每集标准 **9 幕结构**：在引出局限性与下集预告前，先安排独立的一幕系统总结全集闭环与核心优势。
4. **严格环境隔离**：Python 依赖全部封装在项目专属 Conda 前缀环境（`.conda/`），零污染本机基础环境；复杂出版级数学公式交由 Remotion + KaTeX 渲染，无需本机安装庞大的 TeX 套装。

---

## 快速安装为 Agent Skill

### 方式一：安装为本机全局 Skill（Antigravity）
将 `skills/ml-algo-video-studio` 复制到本机全局配置目录：
```powershell
Copy-Item -Recurse -Force .\skills\ml-algo-video-studio "$env:USERPROFILE\.gemini\config\skills\"
```

### 方式二：安装为单个项目的工作区 Skill
将 `skills/ml-algo-video-studio` 复制到目标项目的 `.agents/skills/` 目录下：
```powershell
Copy-Item -Recurse -Force .\skills\ml-algo-video-studio "<your-project>\.agents\skills\"
```
