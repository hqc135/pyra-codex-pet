# 焰 · 灵动版 | Pyra HD for Windows & Codex

## Windows HD · v1.4.0

**[下载 PyraHD.exe](https://github.com/hqc135/pyra-codex-pet/releases/download/v1.4.0/PyraHD.exe)** · [高清 MP4 预览](https://github.com/hqc135/pyra-codex-pet/releases/download/v1.4.0/PyraHD-Motion.mp4) · [使用和构建说明](windows/README.txt) · [源码](windows/) · [SHA-256](https://github.com/hqc135/pyra-codex-pet/releases/download/v1.4.0/SHA256SUMS)

![Windows 招手、跳跃与双向跑步](preview/windows-motion.gif)

在 Windows 10 / 11 上运行 PyraHD.exe。单击看焰眨眼招手，双击让她跳起来。右键勾选「跟着鼠标走」可查看双向跑步和脚下火星，也可以点播「指尖弹火」。支持拖动与滚轮缩放。升级时先从托盘退出旧版，再替换程序，设置会保留。

Run PyraHD.exe on Windows 10 or 11. Click to wave, double-click to jump, or enable cursor following from the context menu. Exit the old version before replacing the executable.

## Codex · v1.3.0

《异度神剑 2》焰的非官方 Q 版桌宠。v1.3.0 将指尖弹火、眨眼招手、跳跃和双向跑步放进同一张动态 WebP 图集。

**[下载 Codex 灵动版 · Pyra-Motion.zip](https://github.com/hqc135/pyra-codex-pet/releases/download/v1.3.0/Pyra-Motion.zip)** · [正式发布页](https://github.com/hqc135/pyra-codex-pet/releases/tag/v1.3.0) · [SHA-256](https://github.com/hqc135/pyra-codex-pet/releases/download/v1.3.0/SHA256SUMS)

![招手、跳跃、向右跑、向左跑](preview/motion.gif)

![指尖弹火待机预览](preview/idle.gif)

## 安装 · Installation

1. 下载并解压 Pyra-Motion.zip，将 pet.json 和 spritesheet.webp 放到同一目录。Windows 默认目录为 %USERPROFILE%\.codex\pets\pyra-motion-hd\，其他平台为 ~/.codex/pets/pyra-motion-hd/。如设置了 CODEX_HOME，使用该目录下的 pets/pyra-motion-hd/。
2. 打开 Codex 桌宠选择器，选择 **焰 · 灵动版**。此版本使用独立 ID，可与旧赛璐璐版和像素版共存。部分客户端会自动同步到账号宠物库。
3. 播放效果取决于客户端对动态 WebP 的支持。如果只显示静态画面，可改用 [v1.2.0 赛璐璐版](https://github.com/hqc135/pyra-codex-pet/releases/download/v1.2.0/Pyra-Cel.zip)。

Extract both files into ~/.codex/pets/pyra-motion-hd/ or $CODEX_HOME/pets/pyra-motion-hd/. Select **焰 · 灵动版**. Keep the animated WebP intact. The earlier pyra-cel edition can remain installed.

## 动作与图集 · Sprite layout

动态 WebP 共 166 帧，每帧 40 毫秒，循环 6.64 秒。前五行的同动作格同步更新，进入动作时可能从循环中途开始。第 0 行的中立姿势与第 5–10 行保留原有图像。下表列出每行使用的格数。

The 1536 × 2288 atlas contains 192 × 208 cells. Its first five rows animate on a shared 25 fps timeline. Row and column indices start at zero.

| Row | 动作 / State | Cells |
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

## 校验与打包 · Development

在仓库根目录运行以下命令。使用 Python 3.10+ 和支持动态 WebP 的 Pillow。

    python -m pip install Pillow
    python tools/pet.py check
    python tools/pet.py pack

校验工具逐帧检查时长、透明格、同步和静态区。打包时保留原始 WebP，输出 build/Pyra-Motion.zip 与 build/SHA256SUMS。[旧版静态图集工具](https://github.com/hqc135/pyra-codex-pet/tree/v1.2.0/tools) 适用于 v1.2.0。

The pack command validates all 166 frames and preserves the original WebP bytes.

## 许可与致谢 · License and credits

Windows 源代码、工具代码和说明文档采用 [MIT 许可证](LICENSE)。本项目为 AI 辅助制作的非官方同人作品。角色、美术图集和预览图不在 MIT 授权范围内。焰与《异度神剑 2》的相关权利归各自权利人所有。

The Windows source code, tooling and documentation are [MIT licensed](LICENSE). This unofficial fan project uses AI-assisted artwork. The character, artwork, and previews are excluded from the software license. All rights to Pyra and *Xenoblade Chronicles 2* remain with their respective owners. This project is unaffiliated with Nintendo, Monolith Soft, and OpenAI.

[角色设计参考 · Character design notes](https://www.nintendo.com/jp/switch/adena/production-notes/index-17.html)
