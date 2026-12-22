# AE2 Light UI Compat

[English](README.md) | **简体中文**

[![Forge CI 构建状态](https://github.com/yxchen-leo/AE2-Light-UI-Compat/actions/workflows/forge.yml/badge.svg?branch=main&event=push)](https://github.com/yxchen-leo/AE2-Light-UI-Compat/actions/workflows/forge.yml?query=branch%3Amain+event%3Apush "main 分支推送构建")
[![AE2 Light UI Compat 发布说明 v1.2.8-build.20261222](https://img.shields.io/badge/Release-v1.2.8--build.20261222-c34b14?style=flat-square)](https://github.com/yxchen-leo/AE2-Light-UI-Compat/releases/tag/v1.2.8-build.20261222 "AE2 Light UI Compat 发布说明 v1.2.8-build.20261222")

## 项目概述

适用于 **Minecraft 1.20.1 / Forge** 的 AE2 客户端按钮适配模组。为通过 AE2 控件体系注册的按钮提供独立的浅色贴图和清晰的文字颜色，避免全局替换 Minecraft 通用按钮贴图。

按钮材质在客户端生效。多人游戏如需启用可选的 mekmm 战利品检查，服务端也要安装本 JAR。

已发布 **1.2.8**：整理代码、补齐离线 Mixin 验证，并加强配套资源包完整性检查。见[更新说明](docs/releases/1.2.8.md)。

## 运行依赖

[![Minecraft 1.20.1 Forge](https://img.shields.io/badge/Minecraft-1.20.1_Forge-22699a?style=flat-square)](https://files.minecraftforge.net/net/minecraftforge/forge/index_1.20.1.html "下载适用于 Minecraft 1.20.1 的 Forge")

| 组件 | 支持目标 |
| --- | --- |
| Minecraft | 1.20.1 |
| 模组加载器 | Forge 47.x |
| Applied Energistics 2 | 15.x，并安装其必需依赖 |
| 资源包 | AE2 & Addons Texture Backport，或提供专用按钮贴图的其他资源包 |
| 安装位置 | GUI 安装客户端；mekmm 战利品修复也需安装到独立服务器 |

构建和离线注入验证使用 **Forge 47.4.0 / AE2 15.4.11**。此版本不支持 Fabric、NeoForge 或其他 Minecraft 版本。

2026.12.17 版整合包使用 Forge 47.4.20 和 AE2 15.4.12。上面的版本标明离线验证环境。

## 安装与升级

[![下载 AE2-Light-UI-Compat-Forge-1.20.1-1.2.8.jar](https://img.shields.io/badge/Download-JAR-08785d?style=flat-square)](https://github.com/yxchen-leo/AE2-Light-UI-Compat/releases/download/v1.2.8-build.20261222/AE2-Light-UI-Compat-Forge-1.20.1-1.2.8.jar "下载 AE2-Light-UI-Compat-Forge-1.20.1-1.2.8.jar")
[![配套版本 · AE2 & Addons Texture Backport v1.2.8](https://img.shields.io/badge/Textures-v1.2.8-6953aa?style=flat-square)](https://github.com/yxchen-leo/AE2-Addons-Texture-Backport/releases/tag/v1.2.8 "配套版本 · AE2 & Addons Texture Backport v1.2.8")
[![全部发布版本](https://img.shields.io/badge/GitHub-Releases-236886?style=flat-square)](https://github.com/yxchen-leo/AE2-Light-UI-Compat/releases "全部发布版本")

1. 安装 Minecraft 1.20.1 对应的 Forge、AE2 及其必需依赖；AE2 15.4.11 包括 GuideME 依赖。
2. 从 [v1.2.8-build.20261222](https://github.com/yxchen-leo/AE2-Light-UI-Compat/releases/tag/v1.2.8-build.20261222) 下载 `AE2-Light-UI-Compat-Forge-1.20.1-1.2.8.jar`。自行构建时取 `build/libs/` 下的同名文件。
3. 将 JAR 放入客户端游戏实例的 `mods` 文件夹。
4. 单独下载 [AE2 及附属材质包 1.2.8](https://github.com/yxchen-leo/AE2-Addons-Texture-Backport/releases/tag/v1.2.8)，在客户端资源包设置中启用。
5. 更新时移除旧版适配模组，包括旧名称 `AE2-Isolated-Light-Buttons` 的 JAR，只保留一个版本。

如果未提供专用按钮贴图，模组会保留原来的按钮渲染。游玩时不需要 Gradle 或项目源码。

## 功能与兼容性

- 为受支持的 AE2 按钮提供独立浅色贴图，包括优先级调整按钮。
- 使用高版本普通、悬停、禁用配色与无阴影文字，并保留透明度；仅有旧文字按钮贴图时保留旧调色方案。
- 专用贴图不存在时自动恢复原样，包括关闭资源包并完成资源重载之后。
- GUI 功能在客户端生效；mekmm 战利品兼容也支持服务端，独立服务器需安装本 JAR 才能启用该修复。

本模组是 **AE2 & Addons Texture Backport（AE2 及附属高版本材质移植）** 的按钮适配组件。GUI、物品、方块和动画材质由独立资源包提供；这个 JAR 不包含资源包，也不会单独替换全部 AE2 界面。

附属模组的控件若使用 AE2 的控件注册体系，也可能得到适配。自行创建的按钮或使用独立渲染方式的控件不会自动被覆盖，因此不承诺兼容所有附属模组。

### 为什么需要这个模组

将高版本 AE2 界面材质移植到 Minecraft 1.20.1 时，部分控件仍使用 Minecraft 的通用按钮渲染。例如，机器优先级界面的 `+1`、`+5` 等按钮可能在周围界面变为浅色后依然保持旧样式。如果通过资源包直接替换通用按钮贴图，游戏其他界面的按钮也会改变。

本模组会标记通过 AE2 控件容器注册的按钮，让这些按钮读取独立贴图。配套资源包因此可以单独调整它们的样式，同时保留其他按钮的原有外观。

### v1.2.1 数据兼容

配套资源包移除了不兼容的 GuideME 页面和四个自定义加载器模型覆盖。可选的服务端检查使用 [mekmm 1.1.2 的 70 条候选规则](src/main/resources/compat/mekmm-1.1.2-optional-loot.json)。仅在表 ID 与内容哈希均匹配、对应方块和物品又都未注册时跳过该表。修改过的表及已有机器保持原样。实际跳过数量取决于注册表和已加载的数据包。2026.12.17 版整合包使用 mekmm 1.2.1，具体结果请以该服务器日志为准。参见[早期兼容性验证](docs/1.2.1-compatibility.md)。

### 工具栏变更记录

1.1.0 新增 1.21.1 风格的左侧工具栏：连续底板连接主面板，按可见按钮数量伸缩；按钮背景为 18×20，排列间隔为 6，支持悬停下沉和键盘焦点样式。适配通过 `VerticalButtonBar` 注册的普通图标按钮；半尺寸按钮保留原绘制。按钮操作与 16×16 点击区域保持 AE2 原有行为。

新增资源为 `assets/ae2lightuicompat/textures/gui/vertical_buttons_bg.png` 和 `toolbar_buttons.png`。两张贴图同时存在时启用侧栏适配，资源重载后重新判定。资源包将公共侧栏设为 `left: 3, top: 1`，使底板覆盖主面板边缘；合成状态页保留独立定位。

1.1.0 已通过 Forge 47.4.0 / AE2 15.4.11 构建和四个目标类的离线 Mixin 注入检查；尚未在游戏内验收画面。

1.1.1 修正：文字按钮使用高版本的无阴影文字与普通/悬停/禁用配色；CPU 列表侧栏右移 1 像素；统一包裹整个侧栏按钮渲染调用，覆盖水晶科技的独立按钮类与闪电科技追加的状态图标。仅适配注册到 AE2 侧栏的普通 16×16 按钮。六个目标类的离线检查不能代替游戏内复验。

1.1.2 修复 AE2 与兼容附属子页面的返回箭头、优先级入口图标、页签背景和图标偏移，配套资源包修正无线设置/垃圾桶页面定位。专用 `tab_buttons.png` 存在时启用；移除后恢复原有物品图标和渲染。详见 [GUI 核对报告](docs/1.1.2-GUI-audit.md)。

1.1.3 将游戏内模组显示名统一为 **AE2 Light UI Compat**；配套资源包删除四个非法资源路径，并使用英文显示说明。

### 常见问题

- **按钮没有变色：** 确认已启用兼容资源包，且包含下方列出的专用贴图。检查更高优先级的资源包是否覆盖了该贴图，然后使用 `F3 + T` 重载资源。
- **只有部分附属模组按钮改变：** 本模组作用于 AE2 控件体系中的按钮；自定义按钮可能采用其他渲染方式。
- **提示重复模组或缺少依赖：** 移除旧版 JAR，并核对 Minecraft、Forge、AE2 及 AE2 必需依赖的版本。

反馈问题时，请提供相关版本、启用的资源包及其顺序、出现问题的界面、复现步骤，以及截图或相关日志片段。分享日志前请移除个人信息。

## 构建与验证

[![构建与验证 · JDK 17](https://img.shields.io/badge/Build_JDK-17-6953aa?style=flat-square)](build.gradle "Gradle 中的 Java 工具链配置")
[![Maven 版本 1.2.8-build.20261222](https://img.shields.io/badge/Maven-1.2.8--build.20261222-0969da?style=flat-square)](docs/maven.md#简体中文 "GitHub Packages · cyx:ae2-light-ui-compat:1.2.8-build.20261222")

Maven 坐标为 `cyx:ae2-light-ui-compat:1.2.8-build.20261222`。

使用 JDK 17，并设置 `JAVA_HOME`。这是标准 ForgeGradle 工程，无需 Python。Gradle Wrapper 会下载项目指定的 Gradle，工程也包含 Java 工具链自动下载配置。首次构建需要联网。

Windows：

```powershell
.\gradlew.bat build
```

Linux/macOS：

```sh
./gradlew build
```

产物位于 `build/libs/AE2-Light-UI-Compat-Forge-1.20.1-1.2.8.jar`。

在 IntelliJ IDEA 中按 Gradle 工程导入。常用开发命令：

```powershell
.\gradlew.bat genIntellijRuns
.\gradlew.bat runClient
.\gradlew.bat verifyMixins
```

`runClient` 包含 Forge 47.4.0、AE2 15.4.11 和 GuideME 20.1.15。要查看浅色按钮效果，请把兼容资源包放入开发客户端的 `run/resourcepacks` 文件夹并启用。

`verifyMixins` 对 15 个 Minecraft/AE2 目标执行真实 Mixin 注入，并使用 ASM 检查字节码。通过 `-PcompatTestJars=<路径>` 提供 AdvancedAE 测试 JAR 时，会再检查其 5 个目标；缺失可选依赖时明确报告跳过。`build` 会自动执行该任务。发布 JAR 由 ForgeGradle 重映射，Mixin 引用映射由注解处理器生成。

1.0.2 已通过构建，以及开发环境和 Forge 47.4.0 / AE2 15.4.11 生产运行时类的离线注入检查。这些检查不能代替游戏画面验收，本次发布验证没有启动 Minecraft。

```text
├── .editorconfig               # 编辑器格式约定
├── docs/                        # 文档、发布说明与核对记录
├── build.gradle                 # 依赖、ForgeGradle、Mixin 和验证任务
├── settings.gradle
├── gradle.properties            # Minecraft、Forge 和模组版本
├── gradlew / gradlew.bat
├── gradle/wrapper/
├── src/main/java/local/ae2lightuicompat/
├── src/main/resources/          # mods.toml、Mixin 配置及资源元数据
├── src/test/java/               # 离线 Mixin 验证
└── src/test/resources/          # 测试服务配置
```

版本说明及历史核对记录见[文档导航](docs/README.zh-CN.md)。

`build/`、`.gradle/` 和 `run/` 在本地生成，不提交到 Git。没有构建任务运行时可清理构建缓存与日志；`run/` 中需要保留的开发存档请自行留存。发布 JAR 可从 GitHub Releases 获取，本地 `build/libs/` 仅保留当前版本。早期使用的 Python 构建辅助脚本可在 Git 历史中查阅。

## 项目结构与文档

[![文档导航](https://img.shields.io/badge/Docs-Index-236886?style=flat-square)](docs/README.zh-CN.md "文档导航")
[![反馈问题与查看现有议题](https://img.shields.io/badge/GitHub-Issues-565f72?style=flat-square)](https://github.com/yxchen-leo/AE2-Light-UI-Compat/issues "反馈问题与查看现有议题")

### 资源包作者说明

请按 Minecraft 1.20.1 `widgets.png` 的按钮布局提供以下文件：

```text
assets/ae2lightuicompat/textures/gui/widgets.png
```

完整侧栏主题启用时，文字颜色为普通 `#F2F2F2`、悬停 `#517497`、禁用 `#413F54`，不绘制阴影。仅提供 `widgets.png` 的旧主题保留 `#413F54` / `#D2D3DF` 配色；两者均保留透明度。

从 1.0.2 起，内部模组 ID 和贴图命名空间统一为 `ae2lightuicompat`。请配合资源包 1.0.3 或更新版本使用，升级前移除所有旧版适配模组 JAR；不再使用旧 ID 和贴图路径。它们与游戏内显示名称 **AE2 Light UI Compat** 是不同概念。Java 入口类为 `local.ae2lightuicompat.AE2LightUICompat`。

### 协作开发

[首次准备、代码目录与提交范围](COLLABORATION.md)。

## 许可与署名

[![Code · MIT](https://img.shields.io/badge/Code-MIT-a0464b?style=flat-square)](LICENSE "Code · MIT")

本项目的实现、构建配置和文档使用了 OpenAI Codex 提供的大量生成式 AI 辅助，项目起源于用户提出的材质移植适配需求。上述验证说明区分了自动化检查与实际游戏验收。

适配模组代码采用 MIT 许可证。第三方工具和资源包材质遵循各自许可；本仓库的许可证不授予独立材质包的再分发权。本项目是独立适配模组，并非 AE2 官方发布。

开发参考：[Forge 1.20.1 MDK](https://files.minecraftforge.net/net/minecraftforge/forge/index_1.20.1.html)、[SpongePowered Forge Mixin 指南](https://github.com/SpongePowered/Mixin/wiki/Mixins-on-Minecraft-Forge)。
