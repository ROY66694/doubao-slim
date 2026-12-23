#!/usr/bin/env python3
"""豆包 16.3.0 精简版 v4 构建脚本
- 替换 patched/classes26.dex（启动任务手术：InitEffectPlatformTask / InitLazyStartVideoTask / InitAVLinkVeTask 置空）
- 按 LIB_PATS / ASSET_PATS 删除无用 so 与资源
输出: build/doubao_slim_v4.apk
"""
import fnmatch
import os
import time
import zipfile

SRC = os.environ.get("BASE_APK", "doubao_16.3.0.apk")
DST = "build/doubao_slim_v4.apk"
PATCHED_DEX = "patched/classes26.dex"
os.makedirs("build", exist_ok=True)

LIB_PATS = [
    # 地图/定位
    "libAMapSDK_MAP_*", "libBaiduMapSDK_*", "libbdlocation_bridge.so", "liblbs_foundation_android.so",
    # 直播 / RTC 扩展
    "libliveio.so", "libbytertc_ffmpeg_audio_extension.so", "liblivestrategy.so",
    "libliveplayer2.so", "libliveplayer.so", "libRTCFFmpeg.so", "libbytertc_nico_extension.so",
    "libturing_live.so",
    # 相机特效 / 人脸
    "libfacedevice.so", "libtoyger.so", "libedge-algorithm.so",
    # v4：视频编辑/播放引擎与特效平台
    "libttvesdk.so", "libeffect.so", "libttmplayer.so",
    "libavmdl.so", "libavmdlbase.so", "libavmdlv2.so",
]
ASSET_PATS = [
    "assets/map_assets/*", "assets/cfg/a/*", "assets/sdk_amap_style.data", "assets/amap_resource1_0_0.png",
    "assets/model/ttfacemodel/*", "assets/model/ttfaceattrmodel/*",
    "assets/res/action_liveness/*", "assets/toyger.face.dat",
]

t0 = time.time()
zin = zipfile.ZipFile(SRC)
zout = zipfile.ZipFile(DST, "w", allowZip64=True)
removed = []
patched = None
for info in zin.infolist():
    n = info.filename
    base = n.split("/")[-1]
    drop = False
    if n.startswith("lib/") and any(fnmatch.fnmatch(base, p) for p in LIB_PATS):
        drop = True
    elif any(fnmatch.fnmatch(n, p) for p in ASSET_PATS):
        drop = True
    if drop:
        removed.append((n, info.compress_size))
        continue
    if n == "classes26.dex":
        data = open(PATCHED_DEX, "rb").read()
        patched = len(data)
    else:
        data = zin.read(info)
    zi = zipfile.ZipInfo(n, date_time=info.date_time)
    zi.compress_type = info.compress_type
    zi.external_attr = info.external_attr
    zout.writestr(zi, data)
zout.close()
print("patched classes26 size:", patched)
print("removed files:", len(removed), "saved MB:", round(sum(x[1] for x in removed) / 1e6, 1))
print("out size MB:", round(os.path.getsize(DST) / 1e6, 1), "time", round(time.time() - t0, 1))