# C2 配乐制作单 / Score cue sheet

**huangserva · 原始提示词和画面剪点**　Google Lyria 4（`lyria-4`），器乐，A 小调，4/4 拍，目标 150 BPM，每拍 0.4 秒。原请求约 42 秒，返回 41.1947 秒。本片取原始录音的 [0.015, 36.015) 秒。Librosa 对这段录音估计为 152.03 BPM。下表以画面时钟为准，不假定生成音乐严格对拍。

**Original brief**　150 BPM in A minor, 4/4. Original audio measured approximately 152.03 BPM. Use the timecodes below as picture targets. New generations will differ. The original music recording and scored masters are excluded while the team checks distribution permissions.

## 生成时使用的英文原文 / Original input

```text
High-adrenaline classic motorsport hard rock: thunderous live acoustic rock drums with punchy snare and roaring crash cymbals, crunchy overdriven twin electric guitars, soaring melodic twin lead guitar harmonies, gritty picked electric bass. Pure live band energy, sunlit stadium swagger and raw mechanical grit. No synths, no electronic beats, no brass section, no industrial percussion.
Instrumental only, no vocals, no choir, no spoken words. 150 BPM, 4/4, A minor. About 42 seconds.
High driving energy from the very first beat. No intro, no fade-in, no ambient opening.
Dynamic structure with extreme loudness contrast (STRICTLY follow these exact sections and loudness levels):
[0:00 - 0:17.6] Bars 1-11 (MODERATE-HIGH DRIVE, 70% loudness, hold headroom in reserve — NOT the climax yet): punchy live drums, gritty bass, and a tight single crunchy overdriven rhythm guitar riff explode immediately on beat one and drive relentlessly forward. Hold back the twin lead guitars and huge crash cymbals so the chorus later hits dramatically louder and wider.
[0:17.6 - 0:24.0] Bars 12-15 (QUIET STRIPPED-BACK TENSION, 35% loudness, clearly much quieter than 0:00-0:10): pull way back into a tense, low, stripped-back palm-muted bass and muffled floor-tom pulse. Across 0:21-0:24, keep it noticeably quieter while a taut snare roll crescendos straight toward 0:24.0. No silence, no dropout, just coiled quiet tension before the eruption.
[0:24.0 - 0:33.6] Bars 16-21 (MAXIMUM EXPLOSION & CLIMAX, 100% loudness — clearly the LOUDEST, BIGGEST, WIDEST part of the ENTIRE track, louder and fuller than 0:00-0:18!): on the exact downbeat of bar 16 at 0:24.0, the FULL band erupts at maximum stadium volume — roaring wide double-tracked power-chord guitars, blazing twin lead guitar harmonies, thunderous crashing cymbals, and massive pounding live drums blasting relentlessly at PEAK power ALL THE WAY through 0:34.0 without dropping early.
[0:33.6 - 0:42.0] From bar 22: the full band hits one giant final crashing accent right around 0:35.0 and stops, letting a bold sustained overdriven guitar and bass power chord ring and decay naturally through 0:36.0 into silence.
Raw yet polished wide modern live rock mix, punchy kick and snare, crystal-clear downbeats, unmistakably loudest climax from 0:24 to 0:34.
```

## 剪辑表 / Picture cuts

影片从第 0 帧开始，每秒 24 帧。表内结束位置均不包含在本镜。帧数来自 [终版剪辑](../shots/edit.json) 的 N 减去两端各 8 帧。End positions are exclusive.

| 镜头 Shot | 入帧 In | 出帧 Out | 入秒 Start | 出秒 End |
|---|---:|---:|---:|---:|
| GPCD01L | 0 | 72 | 0.00 | 3.00 |
| GPCD02P | 72 | 144 | 3.00 | 6.00 |
| GPCD03Z | 144 | 180 | 6.00 | 7.50 |
| GPCD04R | 180 | 264 | 7.50 | 11.00 |
| GPHD05P | 264 | 336 | 11.00 | 14.00 |
| GPHD06P | 336 | 384 | 14.00 | 16.00 |
| GPHD07R | 384 | 432 | 16.00 | 18.00 |
| GPTD08W | 432 | 516 | 18.00 | 21.50 |
| GPTD09W | 516 | 576 | 21.50 | 24.00 |
| GPTD10W | 576 | 648 | 24.00 | 27.00 |
| GPPD11JF | 648 | 696 | 27.00 | 29.00 |
| GPPD12U | 696 | 756 | 29.00 | 31.50 |
| GPPD13V | 756 | 864 | 31.50 | 36.00 |

| 音乐时间 s | 目标小节 Bars | 编排目标 Musical direction |
|---|---|---|
| 0–17.6 | 1–11 | 首拍直接进入，留出动态余量 / Immediate drive with headroom |
| 17.6–24 | 12–15 | 收窄编制，21 秒起小鼓渐强 / Thin out, build snare from 21 s |
| 24–33.6 | 16–21 | 第 576 帧全乐队进入 / Full band on frame 576 |
| 33.6–36 | 22–23（截断） | 约 35 秒末击并衰减 / Final hit near 35 s and ring out |

## 配入自己的音乐 / Supply your own score

用上方文字自行生成或制作有权使用的音乐。按实际首拍剪齐起点，检查 24 秒落点和片尾。下面的 `start_sample=720` 仅示范原片的 15 毫秒偏移。在 film 目录下按需替换数值，并确保结尾自然衰减。先按 [工程说明](../README.md) 准备 Python 环境。最后一行还需要 UE 完整 Q 序列。

Generate or compose a new score you can use. Align the first attack and the 24-second cue. Adjust the example offset of 720 samples at 48 kHz for your recording. Run from film with the [dependencies](../README.en.md) installed. The last step needs the complete UE Q renders.

```bash
ffmpeg -i ../take.wav -af 'aresample=48000,atrim=start_sample=720,asetpts=PTS-STARTPTS,apad,atrim=end_sample=1728000' -ac 2 -c:a pcm_s24le ../score.wav
python audio/mix.py ../score.wav
MIX="$PWD/build/audio/mix/mix.wav" python post/finish.py
```

输入须为 36 秒、48 kHz 双声道 WAV。混音脚本在 18–19 秒降至 −2.2 dB，19–23.8 秒缓降至 −3 dB，24 秒恢复，随后将音乐调整至 −14.5 LUFS 并计算效果声电平。请勿重复施加这条曲线。

The mixer applies tunnel automation from 18 to 24 seconds, normalizes the music and balances the effects. Feed it a 36-second, 48 kHz stereo WAV without this extra gain curve.
