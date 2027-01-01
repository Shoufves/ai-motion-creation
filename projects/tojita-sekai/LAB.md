# 不装 AE，先试两个光效

这里只渲染单张图，不用下载大包或准备音乐。下面两行分别是同一段着色器在两个帧号的结果，而非成片裁切。

![湖光的扩散和光线的短曝光](images/layers.jpg)

在仓库的 projects/tojita-sekai 目录执行，推荐 Python 3.11 和支持 OpenGL 3.3 的桌面环境。

```sh
python -m pip install moderngl Pillow
python lab.py lake --frame 8263
python lab.py lake --frame 8273
python lab.py light --frame 10981
python lab.py light --frame 10984
```

输出为当前目录下的 960 × 540 PNG。文件已存在时程序拒绝覆盖，另加 `--out experiment.png` 即可。无显示的服务器需要另外配置可用的 OpenGL 上下文。没有声音，也不会访问网络。

## 光为什么会像贴纸？

看 [radiance.glsl](source/分段制作/联修/终修/制作/radiance.glsl) 的两个变量。spread 决定散开的半径，breath 决定亮度。F8260–8282 里，面积增长而能量衰减。试着只固定其中一个量：第一种像在做淡出，另一种像光斑迎面撞来。把两条曲线分开才得到余晖。实验只展示光层，不带湖底、噪点与调色。

## 一根直线能有多快？

[streak.glsl](source/分段制作/09/负片/streak.glsl) 是 09 设计过程中的光迹研究。每根光线都有自己出现的时刻、角度和持续时间。观察 exposure 里的 reach 和 behind：一根亮线对应快门打开与闭合之间的一段距离。试改一项 duration，再在相邻几帧间比较。

演示可选 F10945–11045。它提供独立实验用的坐标、插值和哈希函数，**不是最终版全部合成**。最终的 F10965–11007 还用了 [slipstream.glsl](source/分段制作/09/负片/slipstream.glsl) 和 [多次采样](source/分段制作/09/负片/undertow_c.py)，最后才叠入片名。
