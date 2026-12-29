# Psychology Studio

为中文心理口播制作的 **Codex 剪辑与包装 Skill**。从口播原片中挑出完整的观点和例子，让动画解释台词，再从同一组剪点分别制作横版和竖版。

![学习目标的阶梯动画与自我认识的竖版构图](demo/preview.jpg)

[▶ 学习目标怎么定 · 横版 54 秒](demo/landscape.mp4)　｜　[▶ 认识自己看这三点 · 竖版 54 秒](demo/portrait.mp4)

演示为压缩版。原始输出为 1920×1080 和 1080×1920，25 fps，H.264 + AAC。

## 安装到 Codex

在 macOS 或 Linux 终端执行以下命令。若目标目录已存在，先检查并备份自己的修改。

```bash
SKILL="${CODEX_HOME:-$HOME/.codex}/skills/psychology-studio"
git clone https://github.com/ein1x1/psychology-studio.git "$SKILL"
```

在新对话中试试这条指令，将路径替换为自己的素材目录。

> 使用 $psychology-studio 剪辑「我的素材目录」中的口播。先区分不同选题和同题重录。每个选题导出横竖版各一条，用原片真人制作一张 16:9 封面。保留原声和动效音，不加背景音乐。交付前检查字幕、音画同步和封面裁切。

## 这套流程做什么

- **口播精剪**　转写后逐段择优，去掉试讲、口误和冗长气口。保留解释、限定语和结尾。心理科普中区分网络标签与临床诊断。
- **语义动画**　例如把每天五个单词到六个的变化做成书本阶梯，把社会关系做成随讲解展开的节点。全屏动画保留同步人物窗。
- **独立排版**　横版用右下角玻璃小窗，竖版重新安排图形与人物。字幕使用思源宋体粗体，重点放大右倾。音效跟随动作，无配乐。
- **封面**　原片抠像，不重绘五官，不加白边。标题集中在居中 4:3 区域。
- **检查**　检查完整解码、音视频时长和混音对齐，再人工检查嘴型和构图。

## 跑通样例

需要 Python 3.10+、FFmpeg 和 ffprobe，FFmpeg 需支持 libx264。准备 [思源宋体](https://github.com/adobe-fonts/source-han-serif) 的 SourceHanSerifCN-Bold.otf 与 SourceHanSerifCN-Heavy.otf。签名字体为可选项。字体文件不随仓库分发。

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r "$SKILL/requirements.txt"
export SERIF_DIR="/path/to/fonts"
# 可选
# export SIGNATURE_FONT="/path/to/signature.ttf"
python "$SKILL/scripts/preview.py" preview
```

预览脚本用纯色测试画面代替真人，输出 18 张横竖版动画帧。请使用尚不存在的输出目录。预览无需拍摄素材、Blender 或语音识别模型。

## 用自己的素材

先阅读 [SKILL.md](SKILL.md)。这是供 Codex 执行的剪辑流程和两个可运行的项目示例。新选题需要根据转写重新做剪点、字幕、动画与音效时间表。示例没有内置自动选段模型。原片转写可选用本地 whisper.cpp。新建三维素材需要 Blender，封面样例使用 macOS Swift 和 AppKit。

| 文件 | 用途 |
| --- | --- |
| [assemble.py](scripts/assemble.py) | 按秒数入点与出点拼接单机位 16:9 视频和 48 kHz 原声 |
| [example.py](scripts/example.py) | 两期示例的布局、时间线、动画和双画幅输出 |
| [book_blender.py](scripts/book_blender.py) | 在独立 Blender 后台进程生成透明书本序列 |
| [foley.py](scripts/foley.py) | 合成动效音，供示例渲染器使用 |
| [check.py](scripts/check.py) | 导出后解码与同步抽检 |
| [references](references) | 剪点、字幕格式及真人封面手工描边参考 |

同一混音文件不要并发写入。发布含真人画面的作品前，请确认肖像、声音、内容及字体的使用授权。

## 许可

代码、文档和 assets 中的项目图形按 [MIT](LICENSE) 开放。[demo](demo/NOTICE.md) 中的真人成片和预览图仅供观看，不在 MIT 许可范围内。第三方依赖和字体遵循各自许可。
