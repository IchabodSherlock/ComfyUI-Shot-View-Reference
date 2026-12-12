# 按镜头选人物参考

[English](README.en.md) · MIT

让特写用独立脸图、转头用对应角度、全景用全身图，而非同一张全身图管所有镜头。

## 使用

把同一人的已标注单图接到对应输入，选 view。left/right 指鼻尖朝画面哪边。identity_image 接模型的身份参考图槽，不能把它覆盖到接续首帧槽。缺图默认报错；显式允许时才回退正面。

## 安装和自测

在 ComfyUI 的 `custom_nodes` 目录执行：

```sh
git clone https://github.com/IchabodSherlock/ComfyUI-Shot-View-Reference.git
```

重启空闲的 ComfyUI，在 `shot tools` 分类查找。在同一 Python 环境进入本仓库执行 `python smoke_test.py`，只用合成数据，不需要模型或网络。

## 边界

不检测身份、角度或九宫格布局，不放大、不修改像素。只接单张 RGB，调用方需确认它不是一整张拼图。

本工具为解决制作中的具体问题而整理，不主张首创。无云端调用、人物素材或项目配置。
