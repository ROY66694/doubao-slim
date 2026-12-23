# doubao-slim

豆包 16.3.0（com.larus.nova）精简版自动构建，目标设备：红米 7A（3+32GB，骁龙 439，Android 15 自制 ROM）。

## 当前方案 v4

- `patched/classes26.dex`：在原始 classes26.dex 基础上，将以下启动/预加载任务的方法体置空（直接 `return-void`）：
  - `com.larus.init.task.feed.InitEffectPlatformTask.runInternal`
  - `com.larus.init.task.firstframe.InitLazyStartVideoTask.runInternal`
  - `com.larus.init.task.feed.InitAVLinkVeTask.runInternal`
  - `com.larus.init.task.n.run`
- `build.py`：按模式删除 6 个视频/特效 so 库（ttvesdk / effect / ttmplayer / avmdl*）、地图/人脸/直播相关库与资源，并替换 classes26.dex。
- 输出大小约 387MB（原包 445MB）。

## 构建

推送 main 分支或手动运行 `Build Doubao Slim APK` workflow：
- 自动从 release `base-16.3.0` 下载原始 APK
- zipalign + apksigner 签名（keystore: shell.keystore，密码 123456）
- 产物上传到 Actions Artifact，同时发布到 Releases（`build-<run_number>`）

原始 APK 保存在 Releases 的 `base-16.3.0` tag 下（`doubao_16.3.0.apk`，425MB）。