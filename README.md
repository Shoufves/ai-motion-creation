# Tojita Sekai | 封闭的世界

一部 6 分 59 秒的非官方音乐影像，和它背后可以拆开的制作工程。

[下载轻量工程（约 850 MB）](https://github.com/Shoufves/ai-motion-creation/releases/download/tojita-sekai-v1.0/Tojita-Sekai-Edit-v1.0.zip) · [Release 与校验值](https://github.com/Shoufves/ai-motion-creation/releases/tag/tojita-sekai-v1.0) · [打开工程](projects/tojita-sekai/OPEN.md) · [使用许可](LICENSE.md)

> **闪光提示**：工程代理含快速闪烁和高反差画面。对闪光敏感的读者请勿播放。此页面只使用静态图片。

![Tojita Sekai，终修版第 8151 帧](projects/tojita-sekai/images/cover.jpg)

人类消失以后，还有谁记得送花呢？  
一台巨大的机器，在她面前屈下膝来。  
后来，她终于飞出了那片人造的天空。回头望去，一朵花恰好遮住了整个故乡。

## 先从一处镜头开始

打开 Blender 主工程，跳到 **F4570**。在序列编辑器里反复开关第 3 轨：浪尖还是一排频谱，浪身却从分开的竖条变回了一片相连的水。这里改的不是音乐的节拍，而是相邻两座波峰之间的几何形状。

| 想做什么 | 从这里开始 |
| --- | --- |
| 直接打开全片，查看十段衔接与九个终修补丁 | [轻量工程说明](projects/tojita-sekai/OPEN.md)，首选 Blender 4.3 |
| 看白街、机械臂、花野和进入天穹破洞的运镜 | 解压后打开 scenes/，共 9 个独立 .blend |
| 用 AE 重新搭出剪辑 | [Import_Tojita.jsx](projects/tojita-sekai/Import_Tojita.jsx)，需要同一 Release 内的代理 |
| 核对帧号、入点和出点 | [edit.csv](projects/tojita-sekai/edit.csv) · [剪辑生成脚本](projects/tojita-sekai/build_edit.py) |

成片为 1920 × 1080、30 fps，共 12,570 帧。公开版用 960 × 540 静音代理保留真实剪辑，另附可编辑的独立场景。并非把成片反推成 AE 图层，也不是依赖齐备的高清母工程。原曲、分轨、原专辑封面、完整歌词文件、字体程序、私有工作记录和大体积渲染缓存不在发布包内。

## 创作与致谢

- 音乐：**かめりあ（Camellia） / Tojita Sekai**，收录于《heart of android》。
- **Shoufves**：故事、关键分镜、视觉方向、审美把关与最终选择。
- **Codex、制作端 Astra 及协作代理**：按段落参与导演调度、分镜、三维、程序化动效、合成与逐轮核验。部分图像使用生成式工具辅助。动效制作主要使用 Python、ModernGL / GLSL 与 Blender，早期工程也使用了 After Effects。
- 感谢 [novahanser](https://github.com/novahanser/ai-motion-creation) 公开《大地の閾を探して》的制作方法和工程组织范例。

原创文档和设计采用 CC BY-NC 4.0，原创代码采用 PolyForm Noncommercial 1.0.0。仅限许可允许的非商业使用，第三方权利另计。详见[许可说明](LICENSE.md)。
