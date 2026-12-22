# AE2 Light UI Compat

**English** | [简体中文](README.zh-CN.md)

[![Forge CI build status](https://github.com/yxchen-leo/AE2-Light-UI-Compat/actions/workflows/forge.yml/badge.svg?branch=main&event=push)](https://github.com/yxchen-leo/AE2-Light-UI-Compat/actions/workflows/forge.yml?query=branch%3Amain+event%3Apush "Push builds on main")
[![AE2 Light UI Compat release v1.2.8-build.20261222](https://img.shields.io/badge/Release-v1.2.8--build.20261222-c34b14?style=flat-square)](https://github.com/yxchen-leo/AE2-Light-UI-Compat/releases/tag/v1.2.8-build.20261222 "AE2 Light UI Compat release v1.2.8-build.20261222")

## Overview

A client-side button styling companion for Applied Energistics 2 on **Minecraft 1.20.1 with Forge**. It gives buttons registered through AE2's widget system their own light-theme texture and readable text colors, without globally replacing Minecraft's shared button texture.

For the optional mekmm loot check in multiplayer, install the JAR on the server too. The button textures belong on the client.

Release **1.2.8**: code cleanup, expanded offline Mixin verification and resource pack integrity checks. See the [release notes](docs/releases/1.2.8.md).

## Requirements

[![Minecraft 1.20.1 Forge](https://img.shields.io/badge/Minecraft-1.20.1_Forge-22699a?style=flat-square)](https://files.minecraftforge.net/net/minecraftforge/forge/index_1.20.1.html "Download Forge for Minecraft 1.20.1")

| Component | Supported target |
| --- | --- |
| Minecraft | 1.20.1 |
| Mod loader | Forge 47.x |
| Applied Energistics 2 | 15.x, with its required dependencies |
| Resource pack | AE2 & Addons Texture Backport, or another pack providing the dedicated button texture |
| Installation side | Client for GUI; also server for the optional mekmm loot fix |

The build and offline injection checks use **Forge 47.4.0 / AE2 15.4.11**. Fabric, NeoForge, and other Minecraft versions are not supported by this release.

The 2026.12.17 modpack uses Forge 47.4.20 and AE2 15.4.12. The build versions above identify the offline test environment.

## Installation and upgrades

[![Download AE2-Light-UI-Compat-Forge-1.20.1-1.2.8.jar](https://img.shields.io/badge/Download-JAR-08785d?style=flat-square)](https://github.com/yxchen-leo/AE2-Light-UI-Compat/releases/download/v1.2.8-build.20261222/AE2-Light-UI-Compat-Forge-1.20.1-1.2.8.jar "Download AE2-Light-UI-Compat-Forge-1.20.1-1.2.8.jar")
[![Companion release · AE2 & Addons Texture Backport v1.2.8](https://img.shields.io/badge/Textures-v1.2.8-6953aa?style=flat-square)](https://github.com/yxchen-leo/AE2-Addons-Texture-Backport/releases/tag/v1.2.8 "Companion release · AE2 & Addons Texture Backport v1.2.8")
[![All releases](https://img.shields.io/badge/GitHub-Releases-236886?style=flat-square)](https://github.com/yxchen-leo/AE2-Light-UI-Compat/releases "All releases")

1. Install Forge for Minecraft 1.20.1, AE2, and AE2's required dependencies, including GuideME for AE2 15.4.11.
2. Download `AE2-Light-UI-Compat-Forge-1.20.1-1.2.8.jar` from [v1.2.8-build.20261222](https://github.com/yxchen-leo/AE2-Light-UI-Compat/releases/tag/v1.2.8-build.20261222). For a local build use the same file in `build/libs/`.
3. Put the JAR in your client instance's `mods` folder.
4. Enable [AE2 & Addons Texture Backport 1.2.8](https://github.com/yxchen-leo/AE2-Addons-Texture-Backport/releases/tag/v1.2.8) in the client resource pack settings. The ZIP is distributed separately.
5. When upgrading, remove the previous companion JAR, including any old `AE2-Isolated-Light-Buttons` version. Keep only one copy installed.

Without the dedicated resource-pack texture, the mod leaves button rendering unchanged. You do not need Gradle or the source files to play.

## Features and compatibility

- Dedicated light-theme textures for supported AE2 buttons, including priority adjustment controls.
- Modern normal/hover/disabled text colors with no shadow when the toolbar theme is present; preserves text alpha.
- Automatic fallback to the original rendering when the dedicated texture is unavailable, including after disabling the resource pack and reloading resources.
- GUI rendering runs on clients. The optional mekmm loot fix also runs on servers; install this JAR on a dedicated server to enable that fix there.

This mod is the button compatibility component for **AE2 & Addons Texture Backport**. The separate resource pack supplies the backported GUI, item, block, and animated textures. This JAR does not bundle that resource pack or independently replace all AE2 interfaces.

Add-on controls can benefit when they use AE2's widget registration system. Custom add-on renderers and independently created buttons are not automatically covered; compatibility with every add-on is not guaranteed.

### Why this mod exists

When backporting newer AE2 interfaces to Minecraft 1.20.1, some controls still use Minecraft's shared button renderer. Priority adjustment buttons, such as `+1` and `+5`, can retain their original appearance even when the surrounding screen has a light theme. Replacing the shared texture in a resource pack would also change buttons elsewhere in the game.

AE2 Light UI Compat marks buttons registered through AE2's widget container and gives those buttons a dedicated texture. This lets a compatible resource pack style these controls while keeping unrelated buttons in their original style.

### v1.2.1 data compatibility

The companion pack removes incompatible GuideME pages and four custom-loader overrides. The optional server check compares loot table IDs and content hashes against [70 entries from mekmm 1.1.2](src/main/resources/compat/mekmm-1.1.2-optional-loot.json). It skips a matching table only if both the corresponding block and item are absent. Modified tables and existing machines are left alone. The number skipped depends on the loaded registries and data packs. The 2026.12.17 pack uses mekmm 1.2.1. Check the server log for that installation. See the [original compatibility tests](docs/1.2.1-compatibility.md).

### Toolbar history

Version 1.1.0 introduced a 1.21.1-style vertical toolbar with a continuous, dynamically sized background connected to the main panel. Registered full-size toolbar icons use 18×20 backgrounds, spacing 6, hover depression and keyboard focus styling. Half-size icons retain their existing renderer. Original actions and 16×16 hitboxes are preserved. Both `textures/gui/vertical_buttons_bg.png` and `textures/gui/toolbar_buttons.png` must be present in the `ae2lightuicompat` namespace to enable the feature; resource reloads re-evaluate availability.

The companion pack sets the common toolbar origin to `left: 3, top: 1`. Crafting status keeps its own origin. The 1.1.0 build and four offline transformation checks passed for Forge 47.4.0 / AE2 15.4.11; no in-game visual acceptance has been performed.

1.1.1 fixes shadow-free button text and state colors, shifts the CPU-list toolbar by one pixel, and wraps complete toolbar rendering to preserve AE2 Crystal Science and AE2 Lightning Tech custom icons. Applies to registered full-size 16×16 toolbar buttons. Six offline transformation checks do not replace in-game visual acceptance.

1.1.2 adds semantic back arrows for AE2 and compatible addon submenus, the modern priority icon and tab frames/offsets. It fixes the wireless settings/trash entries with pack 1.1.2. Dedicated `tab_buttons.png` enables the feature; removing it restores original item icons and rendering. See [GUI audit](docs/1.1.2-GUI-audit.md) for verified paths and remaining differences.

1.1.3 changes the in-game mod display name to **AE2 Light UI Compat**. The companion pack removes four invalid resource paths and uses an English display description.

### Troubleshooting

- **Buttons still look unchanged:** confirm that the compatible pack is enabled and supplies the texture path below. Check whether a higher-priority pack overrides it, then reload resources with `F3 + T`.
- **Only some add-on buttons change:** the mod applies to buttons registered through AE2's widget system; a custom button may use another rendering path.
- **Duplicate-mod or dependency error:** remove older copies and check your Minecraft, Forge, AE2, and AE2 dependency versions.

For a bug report, include the relevant versions, enabled resource packs and their order, the affected screen, reproduction steps, and a screenshot or relevant log excerpt. Remove personal information from logs before sharing.

## Build and verification

[![Build and verification · JDK 17](https://img.shields.io/badge/Build_JDK-17-6953aa?style=flat-square)](build.gradle "Java toolchain in the Gradle build")
[![Maven version 1.2.8-build.20261222](https://img.shields.io/badge/Maven-1.2.8--build.20261222-0969da?style=flat-square)](docs/maven.md#english "GitHub Packages · cyx:ae2-light-ui-compat:1.2.8-build.20261222")

The Maven coordinates are `cyx:ae2-light-ui-compat:1.2.8-build.20261222`.

Use JDK 17 and set `JAVA_HOME`. This is a standard ForgeGradle project; Python is not required. The Gradle Wrapper downloads the configured Gradle version, and the project includes Java toolchain provisioning. The first build requires internet access.

Windows:

```powershell
.\gradlew.bat build
```

Linux/macOS:

```sh
./gradlew build
```

The output is `build/libs/AE2-Light-UI-Compat-Forge-1.20.1-1.2.8.jar`.

Import the project into IntelliJ IDEA as a Gradle project. Useful development commands:

```powershell
.\gradlew.bat genIntellijRuns
.\gradlew.bat runClient
.\gradlew.bat verifyMixins
```

`runClient` includes Forge 47.4.0, AE2 15.4.11, and GuideME 20.1.15. Add the compatible resource pack to the development client's `run/resourcepacks` folder and enable it to inspect the themed buttons.

`verifyMixins` applies real Mixin transformations to 15 Minecraft/AE2 targets and checks the resulting bytecode with ASM. Five AdvancedAE targets are also checked when its test JAR is provided through `-PcompatTestJars=<path>`; unavailable optional targets are explicitly skipped. It runs as part of `build`. ForgeGradle remaps the release JAR, and the Mixin annotation processor generates its reference map.

For 1.0.2, the build and offline transformations against both development classes and production Forge 47.4.0 / AE2 15.4.11 classes passed. These checks do not replace in-game visual testing; the release verification did not launch Minecraft.

```text
├── .editorconfig               # Editor formatting defaults
├── docs/                        # Documentation, releases and verification records
├── build.gradle                 # Dependencies, ForgeGradle, Mixin and checks
├── settings.gradle
├── gradle.properties            # Minecraft, Forge and mod versions
├── gradlew / gradlew.bat
├── gradle/wrapper/
├── src/main/java/local/ae2lightuicompat/
├── src/main/resources/          # mods.toml, Mixin configuration, pack metadata
├── src/test/java/               # Offline Mixin verification
└── src/test/resources/          # Test service configuration
```

See the [documentation index](docs/README.md) for release notes and historical verification records.

`build/`, `.gradle/`, and `run/` are generated locally and are not tracked. Build caches and logs may be removed when no build is running; keep any development worlds you need from `run/`. Release JARs are published on GitHub Releases; only the current JAR is retained locally in `build/libs/`. Earlier Python build helpers are retained in Git history.

## Project layout and documentation

[![Documentation index](https://img.shields.io/badge/Docs-Index-236886?style=flat-square)](docs/README.md "Documentation index")
[![Issues and bug reports](https://img.shields.io/badge/GitHub-Issues-565f72?style=flat-square)](https://github.com/yxchen-leo/AE2-Light-UI-Compat/issues "Issues and bug reports")

### For resource-pack authors

Provide this file using the Minecraft 1.20.1 `widgets.png` button layout:

```text
assets/ae2lightuicompat/textures/gui/widgets.png
```

With the modern toolbar textures, text uses normal `#F2F2F2`, hover `#517497` and disabled `#413F54`, without shadows. Packs that only supply `widgets.png` retain the legacy dark-text palette (`#413F54` / `#D2D3DF`). Alpha is preserved.

Since 1.0.2, the internal mod ID and texture namespace are `ae2lightuicompat`. Use resource pack 1.0.3 or newer and remove all older companion JARs before upgrading; the old ID and texture path are no longer used. These identifiers are separate from the display name, **AE2 Light UI Compat**. The Java entry point is `local.ae2lightuicompat.AE2LightUICompat`.

### Collaboration

[Initial setup, code layout and contribution scope](COLLABORATION.md) (Chinese).

## License and credits

[![Code · MIT](https://img.shields.io/badge/Code-MIT-a0464b?style=flat-square)](LICENSE "Code · MIT")

The implementation, build configuration, and documentation were developed with substantial generative-AI assistance through OpenAI Codex. The project originated from user-defined requirements for a resource-pack backport. Automated checks are described above so users can distinguish them from in-game verification.

The companion code is licensed under MIT. Third-party tools and resource-pack textures retain their own licenses; this repository's license does not grant redistribution rights to the separate texture pack. This is an independent companion project, not an official AE2 release.

Development references: [Forge 1.20.1 MDK](https://files.minecraftforge.net/net/minecraftforge/forge/index_1.20.1.html) and [SpongePowered's Forge Mixin guide](https://github.com/SpongePowered/Mixin/wiki/Mixins-on-Minecraft-Forge).
