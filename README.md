# 焰 · Pyra HD for Windows & Codex

《异度神剑 2》焰的非官方 Q 版桌宠。v1.2.0 新增指尖弹火，两版可以独立使用。

| Windows HD | Codex |
| --- | --- |
| ![Windows 指尖弹火](preview/fire.gif) | ![Codex 待机示意](preview/idle.gif) |
| [下载 PyraHD.exe](https://github.com/hqc135/pyra-codex-pet/releases/latest/download/PyraHD.exe) | [下载 Pyra-Cel.zip](https://github.com/hqc135/pyra-codex-pet/releases/latest/download/Pyra-Cel.zip) |

**Windows 10 / 11**　运行 PyraHD.exe，右键选择「指尖弹火」即可观看 6.64 秒完整动作。支持拖动、滚轮缩放、鼠标跟随和待机自动播放。[使用和构建说明](windows/README.txt) · [源码](windows/) · [SHA-256](https://github.com/hqc135/pyra-codex-pet/releases/latest/download/SHA256SUMS)

**Codex**　待机循环用 6 帧表现火苗来回弹跳，播放速度由客户端控制。保留中立姿势和其余动作。[查看透明图集](preview/frames.png)

Windows runs offline with .NET Framework 4.8. Right-click and select 指尖弹火 to play the full sequence. The independent Codex edition uses six idle frames.

## Codex 安装


下载上方的 `Pyra-Cel.zip`。压缩包里只有配置文件和透明图集，无需运行任何程序。

- **使用本地宠物目录的 Codex**　将两个文件解压到 `~/.codex/pets/pyra-cel/`。Windows 对应 `%USERPROFILE%\.codex\pets\pyra-cel\`。自定义过 `CODEX_HOME` 的用户请在该目录的 `pets` 下创建 `pyra-cel`。打开桌宠选择器，选择「焰 · 赛璐璐版」。
- **使用账号宠物库的客户端**　解压后把 `spritesheet.webp` 作为附件发给支持自定义桌宠的助手，要求按原图集添加并启用「焰 · 赛璐璐版」。账号宠物库与本地目录可能不会自动同步。

**从旧版升级**　桌宠 ID 仍是 `pyra-cel`。本地用户先备份旧图集，再替换该目录下的 `spritesheet.webp` 即可。使用账号宠物库时，请明确要求用新图集更新已有的「焰 · 赛璐璐版」。原像素版「焰 / Pyra」可以保留。

## Installation

Download **Pyra-Cel.zip** from [Releases](https://github.com/hqc135/pyra-codex-pet/releases/latest). For clients with local pet support, extract both files directly into `~/.codex/pets/pyra-cel/` or `$CODEX_HOME/pets/pyra-cel/`, then select **焰 · 赛璐璐版**. Back up any existing folder with the same ID first.

For account-based pet libraries, attach the extracted `spritesheet.webp` to a chat with custom pet support and ask to import it as a new pet. The ZIP contains only the manifest and image.

**Upgrading**　Back up the old sheet and replace only `pyra-cel/spritesheet.webp`. For account-based libraries, ask to update the existing **焰 · 赛璐璐版** with the new sheet. The separate pixel-art edition can stay installed.

## 动作与图集 · Sprite layout

![Codex idle](preview/idle.gif)

The transparent WebP is 1536 × 2288 pixels. Each cell is 192 × 208 pixels. Rows and columns start at zero.

| Row | 动作 / State | Frames |
| --- | --- | --- |
| 0 | 待机 / Idle | 6 + neutral at column 6 |
| 1–2 | 向右跑、向左跑 / Run right, run left | 8 each |
| 3 | 招手 / Wave | 4 |
| 4 | 跳跃 / Jump | 5 |
| 5 | 失落 / Failed | 8 |
| 6 | 等待 / Waiting | 6 |
| 7 | 工作 / Working | 6 |
| 8 | 审查 / Review | 6 |
| 9–10 | 视线 / Look clockwise from up | 16 at 22.5° intervals |

## 编辑与打包 · Development

使用 Python 3.10 或更高版本及 Pillow。先拆帧，再编辑 `build/frames/` 里的透明 PNG，保持尺寸不变。`rebuild` 将编辑结果写入 `build/`，不会改写仓库中的原图。

Run from the repository root with Python 3.10+ in a virtual environment.

```sh
python -m pip install Pillow
python tools/pet.py check
python tools/pet.py unpack
# Edit any of the 74 RGBA PNGs under build/frames/.
python tools/pet.py rebuild
```

To package the **original** WebP, run `python tools/pet.py pack`. Both packaging commands write `build/Pyra-Cel.zip` and `build/SHA256SUMS`. Save your edited build before running `pack`. To protect existing edits, `unpack` stops if `build/frames/` already exists.

## 许可与致谢 · License and credits

Windows 源代码、工具代码和说明文档采用 [MIT 许可证](LICENSE)。本项目为 AI 辅助制作的非官方同人作品。角色、美术图集和预览图不在 MIT 授权范围内。焰与《异度神剑 2》的相关权利归各自权利人所有。

The Windows source code, tooling and documentation are [MIT licensed](LICENSE). This unofficial fan project uses AI-assisted artwork. The character, artwork, and previews are excluded from the software license. All rights to Pyra and *Xenoblade Chronicles 2* remain with their respective owners. This project is unaffiliated with Nintendo, Monolith Soft, and OpenAI.

[角色设计参考 · Character design notes](https://www.nintendo.com/jp/switch/adena/production-notes/index-17.html)
