"""
Reusable Audio-Driven Timeline Builder for ML Algo Cinema Episodes.

Usage:
  V:\ml-algo-cinema\.conda\python.exe build_audio_timeline.py \
      --project V:\ml-algo-cinema \
      --script V:\ml-algo-cinema\scripts\ep02_narration.json \
      --ep ep02

Features:
  - Synthesizes each narration cue using Microsoft neural TTS (edge-tts) with caching.
  - Inserts natural lead-in (0.40s) and per-cue pauses using isolated Conda ffmpeg/ffprobe.
  - Outputs per-act stereo MP3 tracks to remotion_studio/public/audio/<ep>/act*.mp3.
  - Exports exact millisecond + frame timeline to remotion_studio/src/data/<ep>_timeline.json
    consumed by both Manim (TimelineSync) and Remotion (<Series> + <SyncSubtitleBar>).
"""
import argparse
import asyncio
import json
import math
import subprocess
from pathlib import Path

import edge_tts


def get_duration(ffprobe_bin: str, mp3_path: Path) -> float:
    cmd = [
        ffprobe_bin, "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(mp3_path),
    ]
    return float(subprocess.check_output(cmd, text=True).strip())


def make_silence(ffmpeg_bin: str, seconds: float, out_path: Path):
    cmd = [
        ffmpeg_bin, "-y", "-v", "error",
        "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
        "-t", f"{seconds:.3f}",
        "-q:a", "2", "-acodec", "libmp3lame",
        str(out_path),
    ]
    subprocess.check_call(cmd)


def concat_mp3s(ffmpeg_bin: str, parts: list[Path], out_path: Path):
    list_file = out_path.with_suffix(".txt")
    with open(list_file, "w", encoding="utf-8") as f:
        for p in parts:
            f.write(f"file '{p.as_posix()}'\n")
    cmd = [
        ffmpeg_bin, "-y", "-v", "error",
        "-f", "concat", "-safe", "0",
        "-i", str(list_file),
        "-ar", "44100", "-ac", "2", "-b:a", "192k",
        str(out_path),
    ]
    subprocess.check_call(cmd)
    list_file.unlink(missing_ok=True)


async def synth_line(text: str, voice: str, rate: str, out_path: Path):
    if out_path.exists() and out_path.stat().st_size > 1000:
        return
    comm = edge_tts.Communicate(text=text, voice=voice, rate=rate)
    await comm.save(str(out_path))


async def build(project_root: Path, script_json: Path, ep_slug: str):
    tmp_dir = project_root / "scripts" / f"tmp_tts_{ep_slug}"
    audio_out_dir = project_root / "remotion_studio" / "public" / "audio" / ep_slug
    timeline_out = project_root / "remotion_studio" / "src" / "data" / f"{ep_slug}_timeline.json"

    ffmpeg_bin = str(project_root / ".conda" / "Library" / "bin" / "ffmpeg.exe")
    ffprobe_bin = str(project_root / ".conda" / "Library" / "bin" / "ffprobe.exe")

    tmp_dir.mkdir(parents=True, exist_ok=True)
    audio_out_dir.mkdir(parents=True, exist_ok=True)
    timeline_out.parent.mkdir(parents=True, exist_ok=True)

    cfg = json.loads(script_json.read_text(encoding="utf-8"))
    voice = cfg.get("voice", "zh-CN-YunyangNeural")
    rate = cfg.get("rate", "+10%")
    fps = int(cfg.get("fps", 30))

    tasks = []
    for act in cfg["acts"]:
        for idx, cue in enumerate(act["cues"]):
            mp3_file = tmp_dir / f"{act['id']}_{idx:02d}_{cue['key']}.mp3"
            tasks.append(synth_line(cue["text"], voice, rate, mp3_file))

    print(f"Synthesizing {len(tasks)} cues with {voice} ({rate})...")
    await asyncio.gather(*tasks)

    timeline = {
        "episode": cfg["episode"],
        "title": cfg["title"],
        "fps": fps,
        "totalSeconds": 0.0,
        "totalFrames": 0,
        "acts": [],
    }

    global_sec = 0.0
    for act in cfg["acts"]:
        parts: list[Path] = []
        act_cues = []
        local_sec = 0.0

        lead_in = tmp_dir / f"{act['id']}_leadin.mp3"
        make_silence(ffmpeg_bin, 0.40, lead_in)
        parts.append(lead_in)
        local_sec += 0.40

        for idx, cue in enumerate(act["cues"]):
            mp3_file = tmp_dir / f"{act['id']}_{idx:02d}_{cue['key']}.mp3"
            dur = get_duration(ffprobe_bin, mp3_file)
            pause = float(cue.get("pause", 0.55))

            start_sec = local_sec
            end_sec = local_sec + dur
            act_cues.append({
                "key": cue["key"],
                "text": cue["text"],
                "startSec": round(start_sec, 3),
                "endSec": round(end_sec, 3),
                "audioDur": round(dur, 3),
                "slotDur": round(dur + pause, 3),
                "startFrame": int(round(start_sec * fps)),
                "endFrame": int(round(end_sec * fps)),
            })

            parts.append(mp3_file)
            sil = tmp_dir / f"{act['id']}_{idx:02d}_sil.mp3"
            make_silence(ffmpeg_bin, pause, sil)
            parts.append(sil)
            local_sec += dur + pause

        act_audio_out = audio_out_dir / f"{act['id']}.mp3"
        concat_mp3s(ffmpeg_bin, parts, act_audio_out)
        actual_dur = get_duration(ffprobe_bin, act_audio_out)
        dur_frames = int(math.ceil(actual_dur * fps))

        timeline["acts"].append({
            "id": act["id"],
            "chapterTitle": act["chapterTitle"],
            "manimScene": act["manimScene"],
            "audioFile": f"audio/{ep_slug}/{act['id']}.mp3",
            "durationSec": round(actual_dur, 3),
            "durationInFrames": dur_frames,
            "cues": act_cues,
        })
        global_sec += actual_dur
        print(f"  [{act['id']}] {act['chapterTitle']}: {actual_dur:.2f}s ({dur_frames} frames)")

    timeline["totalSeconds"] = round(global_sec, 2)
    timeline["totalFrames"] = sum(a["durationInFrames"] for a in timeline["acts"])
    timeline_out.write_text(json.dumps(timeline, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"DONE! Total: {global_sec:.2f}s ({global_sec/60:.2f} min), {timeline['totalFrames']} frames.")


def main():
    parser = argparse.ArgumentParser(description="Build audio-driven timeline for an episode.")
    parser.add_argument("--project", required=True, help="Project root path, e.g. V:\\ml-algo-cinema")
    parser.add_argument("--script", required=True, help="Path to epXX_narration.json")
    parser.add_argument("--ep", required=True, help="Episode slug, e.g. ep02")
    args = parser.parse_args()
    asyncio.run(build(Path(args.project), Path(args.script), args.ep))


if __name__ == "__main__":
    main()
