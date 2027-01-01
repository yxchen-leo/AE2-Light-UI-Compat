# AE2 Light UI Compat · Maven & Actions

[简体中文](#简体中文) · [English](#english) · [Forge CI](https://github.com/yxchen-leo/AE2-Light-UI-Compat/actions/workflows/forge.yml) · [Releases](https://github.com/yxchen-leo/AE2-Light-UI-Compat/releases)

## 简体中文

当前 Maven 坐标为 `cyx:ae2-light-ui-compat:1.2.9`，仓库地址为 `https://maven.pkg.github.com/yxchen-leo/AE2-Light-UI-Compat`。
默认 JAR 用于 Forge。附加包 `sources` 仅供开发。玩家从 Releases 获取运行文件并按 README 安装所需依赖，
无需在游戏端配置 Maven。POM 不传递编译依赖，避免把命名映射、工具和可选模组引入其他项目。

从旧坐标迁移时，将 `groupId` 改为 `cyx`，按上文选择版本，保留构件名和分类器。请移除同一模组的旧坐标，避免 Gradle 同时载入两份 JAR。Java 包名、模组 ID 和资源命名空间保持不变。

### 构建与发布

1. 使用仓库自带的 Gradle Wrapper。在 Windows 运行 `.\gradlew.bat stageLabPublication`，在 Linux 或 macOS 运行 `bash ./gradlew stageLabPublication`。
   该任务运行 `build` 及项目检查，并在 `build/maven/cyx/ae2-light-ui-compat/` 下生成 Maven 文件。可用 Python 3.11 或更高版本运行 `python .github/ci.py verify build/maven` 复核。
2. 推送到 `main` 或提交面向该分支的 PR 会触发检查。普通提交不会发布。手动运行 `Forge CI` 默认只验证。
3. 首次补发已有 Release 的 Maven 包时，在默认分支手动选择 `packages`。流程核对已发布 JAR 的 SHA-256、模组版本和类清单，复用该 JAR 并读回远端文件。保留已发布的版本和附件。
4. 在 `gradle.properties` 递增 `mod_version`（`MAJOR.MINOR.PATCH`）。本版为 `1.2.9`。更新依赖时同步检查 Forge 的版本范围和中英文说明。每个新构建都使用更高的版本号。
5. 将变更合入默认分支后推送 `v<mod_version>` 标签，例如 `v1.2.9`。CI 校验标签和版本顺序，核对 Maven、运行 JAR 和模组元数据，回读发布文件并检查 SHA-256。
6. 可以在 `docs/releases/<mod_version>.md` 中准备英文与简体中文更新说明。发布时自动附上校验值。请勿覆盖已发布的版本。

## English

The Maven coordinates are `cyx:ae2-light-ui-compat:1.2.9` at `https://maven.pkg.github.com/yxchen-leo/AE2-Light-UI-Compat`.
The default JAR is the Forge runtime. Classifiers `sources` are for developers only. Players install the
runtime from Releases and follow the README for game dependencies. The launcher needs no Maven credentials.
The POM excludes build-only mappings, tooling and optional mods. Declare your own compile dependencies.

To migrate an existing dependency, use `cyx` as the group, select a version listed above and keep the artifact ID and classifier. Remove the old coordinates to avoid loading both JARs. Java packages, mod IDs and resource namespaces are unchanged.

### Build and release

1. Run `.\gradlew.bat stageLabPublication` on Windows or `bash ./gradlew stageLabPublication` on Linux and macOS.
   This runs `build` and the project checks and stages the files under `build/maven/cyx/ae2-light-ui-compat/`.
   Use Python 3.11+ to run `python .github/ci.py verify build/maven` for the additional packaging checks.
2. Pushes and pull requests targeting `main` run verification only. Manual `Forge CI` runs default to verification.
3. To seed Packages for an existing Release, run `packages` manually from the default branch. CI checks
   the shipping JAR's SHA-256, mod version and class list, reuses the exact binary and verifies the uploaded files.
   Existing releases and their assets are preserved.
4. Increase `mod_version` in `gradle.properties` (`MAJOR.MINOR.PATCH`). This release uses `1.2.9`. Keep the Forge dependency ranges and both READMEs in sync. Each new release needs a higher version.
5. After merging to the default branch, push `v<mod_version>`, for example `v1.2.9`. CI checks tag order, Maven coordinates, the runtime file and Forge metadata, then verifies the published SHA-256 digests.
6. To include bilingual notes, add `docs/releases/<mod_version>.md` with English and Simplified Chinese sections. CI appends checksums. Never overwrite a published version.
