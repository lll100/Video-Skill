"""
全局赛博全息视觉主题（与 Remotion 端 theme.ts 100% 色彩同步）
"""
import shutil
from manim import *

# ===== Cyber-Holographic Color Palette =====
BG_OBSIDIAN   = "#030712"  # 深空黑曜石底色
GRID_COLOR    = "#1E293B"  # 低调科技暗网格
CYAN_VEC      = "#22D3EE"  # 法向量 w / 斜率 w / 良性样本
MAGENTA_POS   = "#F472B6"  # 残差 / 恶性样本 / 学习率过载
GOLD_MARGIN   = "#FACC15"  # 决策边界 / 最佳拟合线 / 支持向量
EMERALD_SAFE  = "#34D399"  # 约束满足 / 收敛最优 / 安全区
PURPLE_BIAS   = "#A855F7"  # 偏置 b / 截距 b / 对比曲线
ROSE_ALARM    = "#F43F5E"  # 爆炸 NaN / 漏诊 / 过载警报
TEXT_MAIN     = "#F8FAFC"
TEXT_MUTED    = "#94A3B8"

HAS_LATEX = bool(shutil.which("xelatex") or shutil.which("latex"))


def get_cn_tex_template() -> TexTemplate:
    """支持 XeLaTeX 规范中文 + 出版级 AMS 数学排版模板"""
    tpl = TexTemplate(tex_compiler="xelatex", output_format=".xdv")
    tpl.add_to_preamble(r"\usepackage{xeCJK}")
    tpl.add_to_preamble(r"\usepackage{amsmath, amssymb, bm}")
    tpl.add_to_preamble(r"\setCJKmainfont{Microsoft YaHei}")
    return tpl


def smart_math(latex_str: str, fallback_markup: str, font_size: int = 36, color=TEXT_MAIN) -> Mobject:
    """
    自适应数学渲染：
    - 若本机已安装 MiKTeX / TeX Live，直接调用原生 MathTex 出版级渲染；
    - 若暂未安装 LaTeX，则优雅降级为 Pango MarkupText (Cambria Math / Times New Roman)，
      保证随时可零报错渲染高清样片，并由 Remotion 端的 KaTeX 承担最终复杂公式叠加！
    """
    if HAS_LATEX:
        return MathTex(latex_str, font_size=font_size, color=color)
    return MarkupText(
        fallback_markup,
        font="Times New Roman",
        font_size=int(font_size * 0.72),
        color=color,
    )


def make_label(text: str, font_size: int = 24, color=TEXT_MAIN, weight=NORMAL) -> Text:
    """统一中文现代无衬线标注"""
    return Text(text, font="Microsoft YaHei", font_size=font_size, color=color, weight=weight)


def make_glow_dot(point, color=CYAN_VEC, radius=0.09) -> VGroup:
    """多层叠加模拟电影级 Volumetric Bloom 发光粒子点"""
    outer = Dot(point=point, radius=radius * 2.5, color=color, fill_opacity=0.18)
    mid   = Dot(point=point, radius=radius * 1.45, color=color, fill_opacity=0.45)
    core  = Dot(point=point, radius=radius * 0.65, color=WHITE, fill_opacity=0.95)
    return VGroup(outer, mid, core)


def make_laser_line(start, end, color=GOLD_MARGIN, stroke_width=3.5) -> VGroup:
    """三层发光激光束（外晕 + 主光 + 白炽内核）"""
    glow = Line(start, end, color=color, stroke_width=stroke_width * 3.8, stroke_opacity=0.22)
    beam = Line(start, end, color=color, stroke_width=stroke_width, stroke_opacity=0.95)
    core = Line(start, end, color=WHITE, stroke_width=max(1.0, stroke_width * 0.32), stroke_opacity=0.85)
    return VGroup(glow, beam, core)


def configure_holo_scene(scene: Scene):
    """统一初始化黑曜石背景"""
    scene.camera.background_color = BG_OBSIDIAN
