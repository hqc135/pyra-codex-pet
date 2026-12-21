# 焰 · 赛璐璐版 | Pyra for Codex

《异度神剑 2》焰的非官方 Q 版桌宠。她会在你工作时低头敲键盘，等你回复时双手合在胸前，审查代码时托腮细看。

A fan-made, cel-shaded Pyra from *Xenoblade Chronicles 2*. She blinks, waves, runs, jumps, and looks in 16 directions.

**[下载安装包 · Download ZIP](https://github.com/hqc135/pyra-codex-pet/releases/latest/download/Pyra-Cel.zip)** · [动画分帧 / All frames](preview/frames.png) · [校验值 / SHA-256](https://github.com/hqc135/pyra-codex-pet/releases/latest/download/SHA256SUMS)

## v1.1.0 · 画面优化 / Clearer sprites

新版从原始动作图重新取样，减少重复缩放。待机首帧中，焰的高度从 183 像素增加到 200 像素。每帧仍为 192 × 208 像素，大幅放大时仍会变柔和。

The new sheet uses more of each 192 × 208 cell. Pyra stands 200 pixels tall in the first idle frame, up from 183. The frame size is unchanged, so large zoom levels will still soften the artwork.

| [v1.0.0](https://github.com/hqc135/pyra-codex-pet/releases/tag/v1.0.0) | [v1.1.0](https://github.com/hqc135/pyra-codex-pet/releases/tag/v1.1.0) |
| --- | --- |
| ![Original animation](https://raw.githubusercontent.com/hqc135/pyra-codex-pet/v1.0.0/preview/pyra.gif) | ![Optimized animation](preview/pyra.gif) |

## 安装

下载上方的 `Pyra-Cel.zip`。压缩包里只有配置文件和透明图集，无需运行任何程序。

- **使用本地宠物目录的 Codex**　将两个文件解压到 `~/.codex/pets/pyra-cel/`。Windows 对应 `%USERPROFILE%\.codex\pets\pyra-cel\`。自定义过 `CODEX_HOME` 的用户请在该目录的 `pets` 下创建 `pyra-cel`。打开桌宠选择器，选择「焰 · 赛璐璐版」。
- **使用账号宠物库的客户端**　解压后把 `spritesheet.webp` 作为附件发给支持自定义桌宠的助手，要求按原图集添加并启用「焰 · 赛璐璐版」。账号宠物库与本地目录可能不会自动同步。

**从 v1.0.0 升级**　桌宠 ID 仍是 `pyra-cel`。本地用户先备份旧图集，再替换该目录下的 `spritesheet.webp` 即可。使用账号宠物库时，请明确要求用新图集更新已有的「焰 · 赛璐璐版」。原像素版「焰 / Pyra」可以保留。

## Installation

Download **Pyra-Cel.zip** from [Releases](https://github.com/hqc135/pyra-codex-pet/releases/latest). For clients with local pet support, extract both files directly into `~/.codex/pets/pyra-cel/` or `$CODEX_HOME/pets/pyra-cel/`, then select **焰 · 赛璐璐版**. Back up any existing folder with the same ID first.

For account-based pet libraries, attach the extracted `spritesheet.webp` to a chat with custom pet support and ask to import it as a new pet. The ZIP contains only the manifest and image.

**Upgrading from v1.0.0**　Back up the old sheet and replace only `pyra-cel/spritesheet.webp`. For account-based libraries, ask to update the existing **焰 · 赛璐璐版** with the new sheet. The separate pixel-art edition can stay installed.

## 动作与图集 · Sprite layout

![Idle, wave, jump and review poses](preview/poses.png)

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

工具代码和说明文档采用 [MIT 许可证](LICENSE)。本项目为 AI 辅助制作的非官方同人作品。角色、美术图集和预览图不在 MIT 授权范围内。焰与《异度神剑 2》的相关权利归各自权利人所有。

The tooling and documentation are [MIT licensed](LICENSE). This unofficial fan project uses AI-assisted artwork. The character, artwork, and previews are excluded from the software license. All rights to Pyra and *Xenoblade Chronicles 2* remain with their respective owners. This project is unaffiliated with Nintendo, Monolith Soft, and OpenAI.

[角色设计参考 · Character design notes](https://www.nintendo.com/jp/switch/adena/production-notes/index-17.html)
