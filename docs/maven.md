# AE2 Light UI Compat · Maven & Actions

[简体中文](#简体中文) · [English](#english) · [Forge CI](https://github.com/yxchen-leo/AE2-Light-UI-Compat/actions/workflows/forge.yml) · [Releases](https://github.com/yxchen-leo/AE2-Light-UI-Compat/releases)

## 简体中文

当前 Maven 坐标为 `cyx:ae2-light-ui-compat:1.2.8-build.20261222`，仓库地址为 `https://maven.pkg.github.com/yxchen-leo/AE2-Light-UI-Compat`。
默认 JAR 用于 Forge。附加包 `sources` 仅供开发。玩家从 Releases 获取运行文件并按 README 安装所需依赖，
无需在游戏端配置 Maven。POM 不传递编译依赖，避免把命名映射、工具和可选模组引入其他项目。

从旧坐标迁移时，将 `groupId` 改为 `cyx`，保留构件名、版本和分类器。请移除同一模组的旧坐标，避免 Gradle 同时载入两份 JAR。Java 包名、模组 ID 和资源命名空间保持不变。

### 构建与发布

1. 使用仓库自带的 Gradle Wrapper。在 Windows 运行 `.\gradlew.bat stageLabPublication`，在 Linux 或 macOS 运行 `bash ./gradlew stageLabPublication`。
   该任务运行 `build` 及项目检查，并在 `build/maven/cyx/ae2-light-ui-compat/` 下生成 Maven 文件。可用 Python 3.11 或更高版本运行 `python .github/ci.py verify build/maven` 复核。
2. 推送到 `main` 或提交面向该分支的 PR 会触发检查。普通提交不会发布。手动运行 `Forge CI` 默认只验证。
3. 首次补发已有 Release 的 Maven 包时，在默认分支手动选择 `packages`。流程核对已发布 JAR 的 SHA-256、模组版本和类清单，复用该 JAR 并读回远端文件。保留已发布的版本和附件。
4. 发行新版本时更新 `gradle.properties` 中的 `mod_version`。同游戏版本再次构建时，在 `gradle/publication.properties` 使用唯一的 `version=<mod_version>-build.<编号>`，游戏版本升级后同步更新或移除该字段。
   将改动合入默认分支后推送 `v<Maven版本>` 标签。仅当测试、Maven 上传及回读通过后，流水线才会创建双语 Release，核验草稿附件的 SHA-256 后公开。
   若已有相同坐标但文件不同，请使用新构建号。

## English

The Maven coordinates are `cyx:ae2-light-ui-compat:1.2.8-build.20261222` at `https://maven.pkg.github.com/yxchen-leo/AE2-Light-UI-Compat`.
The default JAR is the Forge runtime. Classifiers `sources` are for developers only. Players install the
runtime from Releases and follow the README for game dependencies. The launcher needs no Maven credentials.
The POM excludes build-only mappings, tooling and optional mods. Declare your own compile dependencies.

To migrate an existing dependency, change its `groupId` to `cyx` and keep the artifact ID, version and classifier. Remove the old coordinates to avoid loading both JARs. Java packages, mod IDs and resource namespaces are unchanged.

### Build and release

1. Run `.\gradlew.bat stageLabPublication` on Windows or `bash ./gradlew stageLabPublication` on Linux and macOS.
   This runs `build` and the project checks and stages the files under `build/maven/cyx/ae2-light-ui-compat/`.
   Use Python 3.11+ to run `python .github/ci.py verify build/maven` for the additional packaging checks.
2. Pushes and pull requests targeting `main` run verification only. Manual `Forge CI` runs default to verification.
3. To seed Packages for an existing Release, run `packages` manually from the default branch. CI checks
   the shipping JAR's SHA-256, mod version and class list, reuses the exact binary and verifies the uploaded files.
   Existing releases and their assets are preserved.
4. For a new version set `mod_version` in `gradle.properties`. For another build with the same in-game version,
   set a unique `version=<mod_version>-build.<revision>` in `gradle/publication.properties`. Update or remove that
   override on a game version bump. After merging to the default branch, push a matching `v<Maven-version>` tag.
   CI verifies the build and the published Maven files before creating a bilingual draft release.
   It checks asset SHA-256 digests before publishing. Use a fresh revision if that coordinate already has different files.
