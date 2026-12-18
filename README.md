# 南都繁会图 · 三维长卷

[**下载全卷模型 GLB**](https://raw.githubusercontent.com/Asnow365/nandu-scroll-3d/main/model/Nandu.glb)　·　[观看《金陵入画》MP4](https://raw.githubusercontent.com/Asnow365/nandu-scroll-3d/main/media/Nandu.mp4)　·　[展开 24,000 像素长图](https://raw.githubusercontent.com/Asnow365/nandu-scroll-3d/main/media/Nandu-24K.jpg)　·　[下载完整工程 ZIP](https://github.com/Asnow365/nandu-scroll-3d/archive/refs/heads/main.zip)

红伞下，一乘轿子沿着田埂进城。循着官道向左，先过张楼，再挤进戏棚下的人群。高跷从铺面前走过，隔着一排瓦屋，两条龙舟在柳岸间相迎。

<a href="media/Market.webp"><img src="media/Market.webp" width="100%" alt="从上空绕过高跷、彩狮和鳌山灯棚，越过商铺望见龙舟"></a>

### 月上金陵

<a href="media/Palace.webp"><img src="media/Palace.webp" width="100%" alt="月下绕过宫门，青绿重檐之间透出朱廊与灯火"></a>

## 沿原画从右向左看

<a href="https://raw.githubusercontent.com/Asnow365/nandu-scroll-3d/main/media/Nandu-24K.jpg"><img src="media/Scroll.jpg" width="100%" alt="完整三维长卷，右为郊野，中为金陵商街，左为宫城"></a>

[《金陵入画》](https://raw.githubusercontent.com/Asnow365/nandu-scroll-3d/main/media/Nandu.mp4) 用十个镜头呈现从春郊到宫城的昼夜变化。时长 30 秒，1728 × 748，24 帧每秒，H.264 视频与 48 kHz AAC 立体声。拨弦、竹笛音色、鼓点和水声由程序合成。两张动图和长图均由同一套三维几何渲染。

| 片中时刻 | 画面细节 |
| --- | --- |
| 00–06 秒 | [春郊红伞与白马](media/Spring.jpg)　[张楼与酒案](media/Inns.jpg) |
| 06–12 秒 | [银铺与看棚](media/Fair.jpg)　[彩龙舟相迎](media/Regatta.jpg) |
| 12–18 秒 | [高跷、狮舞与市招](media/Lions.jpg)　[桥上白马仪仗](media/Procession.jpg) |
| 18–24 秒 | [北市街暮色](media/Archway.jpg)　[朱廊与琉璃瓦](media/Court.jpg) |
| 24–30 秒 | [鳌山灯市](media/Lanterns.jpg)　[月下宫门](media/Moon.jpg) |

## 一个场景，两种游法

**自由游览**　[下载完整工程](https://github.com/Asnow365/nandu-scroll-3d/archive/refs/heads/main.zip) 后解压，打开 `index.html`，按提示选择 `model/Nandu.glb`。支持 WebGL 2，无需联网。也可在项目根目录执行下方命令，打开 [卷首巡游](http://127.0.0.1:3000/#tour)，网页会自动读取模型。

```sh
python3 -m http.server 3000 --bind 127.0.0.1
```

| 想看什么 | 操作 |
| --- | --- |
| 从田野走完全卷 | 右上角问号内点「从卷首巡游」。空格暂停或继续 |
| 查看屋脊和店铺背面 | 左右拖动平移，上下拖动俯仰，按住右键拖动环绕，Q / E 调整纵深 |
| 细看招牌或龙舟 | 双击地面定位，滚轮或双指缩放。手机双指左右环绕，上下平移 |
| 切换夜景和取景 | N 切换昼夜，H 收起界面，R 复位。底部七处标记可随时跳转 |

**三维软件**　用 Blender 导入 glTF 2.0 格式的 [Nandu.glb](model/Nandu.glb)。在场景里选中「由郊市至宫阙」相机并设为活动相机。帧率设为 24，播放 0 至 2400 帧，可看完 100 秒连续运镜。全卷共 1,892,861 个三角面，城郭、水陆街市和 19 艘舟船同在一个根节点下。建筑、街道和岸线连续相接，沿途无需换场或加载分卷。

## 画面依据与取舍

参考中国国家博物馆藏明代《南都繁会图》卷的[全幅图像](https://commons.wikimedia.org/wiki/File:南都繁會圖_01.jpg)，分辨率 15,836 × 2,000。按画面比例布置宫城、青绿远山、牌坊、街市、水岸和田园。商铺前的「京式靴鞋店」「兌換金珠」「萬源號通商銀舖」等字样以几何面写入模型，无需外部贴图。

画卷采用散点透视，同一处建筑可能同时露出几面。为了能从任意角度游览，模型估算了纵深、屋高、遮挡部分和建筑背面。部分招牌按可辨字样补全，人物、店铺和桥梁数量没有逐一照录。夜景为创作性配光，屋内没有完整陈设。

GLB 内含相机和舟船动画，街上人物保持原画式定姿。离线影片另有行人轻摆、柳叶、波光、窗灯和薄雾。网页和通用三维软件的光影有所不同。近看拥挤处可能出现衣物、枝叶和道具局部相交。

## 复现

在 Linux 上使用 Python 3.12、GNU Make、g++ 及带 libx264 编码器的 FFmpeg。生成店招需要 Noto Serif CJK Bold 字体集合，可安装 Debian 的 `fonts-noto-cjk`，或用 `NANDU_FONT` 指向同一字体的 TTC 文件。播放成品无需这些依赖。

```sh
python3 -m pip install -r requirements.txt
make model
make check
make plates loops movie
make verify
```

- `src/ground.py` 给出统一坐标和两岸曲线，`src/world.py` 合成全卷，`src/export.py` 写入单个 GLB。
- `src/canal.cpp` 绘制水面倒影、阴影、薄雾和灯光。`src/show.py` 定义镜头与正交长图，`src/music.py` 合成音轨。
- `make check` 在 5 秒周期内取样 32 次，比较船体的水平凸包、岸线和码头采样点。未覆盖全部桅杆和船桨。
- `make verify` 使用 Blender 检查导入面数、相机首尾位置和舟船运动。下载后可运行 `sha256sum -c SHA256SUMS` 核对原始成品。
