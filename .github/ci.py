"""Check the actual Maven payload, then publish only the files that passed."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
import xml.etree.ElementTree as ET
from zipfile import ZipFile


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def properties(path):
    return dict((k.strip(), v.strip()) for k, v in (s.split("=", 1) for s in
                Path(path).read_text("utf-8").splitlines() if "=" in s and not s.startswith("#")))


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


spec = properties("gradle/publication.properties")
mod = properties("gradle.properties")
repo = spec["repository"]
group, artifact = spec["group"], spec["artifact"]
version = mod["mod_version"]
version_format = re.compile(r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)")
require("version" not in spec and version_format.fullmatch(version),
        "Use a release version in gradle.properties (mod_version) only")
tag = "v" + version
stem = artifact + "-" + version
classifier = ["sources"] + list(filter(None, spec.get("classifiers", "").split(",")))
runtime = spec["base"] + "-" + version + ".jar"
payload = Path("build/ci-payload")
packages = payload / "packages"
assets = payload / "assets"
path = "/".join([group.replace(".", "/"), artifact, version])
pom = stem + ".pom"
jars = [stem + ".jar"] + [stem + "-" + c + ".jar" for c in classifier]


def validate_jar(filename):
    with ZipFile(filename) as jar:
        names = jar.namelist()
        require(not jar.testzip() and len(names) == len(set(names)), "Invalid game JAR")
        info = tomllib.loads(jar.read("META-INF/mods.toml").decode("utf-8-sig"))["mods"]
        require(len(info) == 1 and info[0]["modId"] == mod["mod_id"]
                and info[0]["version"] == mod["mod_version"], "Wrong Forge mod or version")
        classes = {n for n in names if n.endswith(".class")}
        require(classes and not any(n.startswith("appeng/") for n in classes),
                "Empty mod or AE2 compile-only overlay in runtime")
        require(not any(n.endswith(("-dev.jar", "-api.jar", "-sources.jar")) for n in names),
                "Unexpected development archive in game JAR")
        return classes


def check_release_tag():
    require(os.environ["GITHUB_REF_NAME"] == tag, f"Expected tag {tag}")
    # The verification job fetches full history. Older build tags share a Forge version.
    tags = subprocess.check_output(["git", "tag", "--merged", "HEAD", "--list", "v*"], text=True)
    current = tuple(map(int, re.findall(r"[0-9]+", version)))
    for ref in tags.splitlines():
        previous = ref[1:].partition("-build.")[0]
        if ref != tag and version_format.fullmatch(previous):
            require(current > tuple(map(int, re.findall(r"[0-9]+", previous))),
                    f"Bump mod_version above {previous} before publishing")


def verify():
    if os.environ.get("GITHUB_REF_TYPE") == "tag":
        require(os.environ["GITHUB_REF_NAME"] == tag, f"Expected tag {tag}")
    require(re.fullmatch(r"[a-z0-9][a-z0-9-]*", artifact), "Invalid Maven artifact id")
    require(re.fullmatch(r"[A-Za-z0-9_.-]+", group), "Invalid Maven group")
    source = Path(sys.argv[2] if len(sys.argv) > 2 else "build/staging") / path
    require({p.name for p in source.glob("*.jar")} == set(jars), "Unexpected classifier set")
    root = ET.parse(source / pom).getroot()
    for field, value in (("groupId", group), ("artifactId", artifact), ("version", version)):
        require(root.findtext("{*}" + field) == value, f"Invalid POM {field}")
    require(root.findtext("{*}properties/{*}mod.version") == version, "POM mod version mismatch")
    require(not root.findall(".//{*}dependency"), "Build-only dependencies in consumer POM")
    for name in jars + [pom]:
        file = source / name
        require(sha(file) == (source / (name + ".sha256")).read_text().strip(), name + " SHA-256 mismatch")
    classes = validate_jar(source / jars[0])
    for label, name in zip(classifier, jars[1:]):
        with ZipFile(source / name) as jar:
            require(not jar.testzip(), "Bad ZIP data in " + name)
            files = set(jar.namelist())
            if label == "sources":
                require(any(s.endswith(".java") for s in files), "Missing sources")
            elif label == "dev":
                require(classes <= files, "Named JAR missing mod classes")
            elif label in ("key-api", "branch-api"):
                overlay = {s for s in files if s.endswith(".class")}
                require(overlay and all(s.startswith("appeng/") for s in overlay), "Bad AE2 overlay")
    packages.mkdir(parents=True, exist_ok=True)
    assets.mkdir(parents=True, exist_ok=True)
    for file in jars + [pom]:
        shutil.copyfile(source / file, packages / file)
    shutil.copyfile(packages / jars[0], assets / runtime)
    if spec.get("releaseSources") == "true":
        shutil.copyfile(packages / jars[1], assets / (runtime[:-4] + "-sources.jar"))
    if spec.get("releaseDev") == "true":
        shutil.copyfile(packages / (stem + "-dev.jar"), assets / (runtime[:-4] + "-dev.jar"))
    if spec.get("distribution") == "true":
        dist = Path("build/distributions") / (runtime[:-4] + "-source-project.zip")
        with ZipFile(dist) as project:
            require({"gradle/lab-publishing.gradle", "gradle/publication.properties"} <= set(project.namelist()),
                    "Missing publication configuration in source distribution")
        shutil.copyfile(dist, assets / dist.name)
    if spec.get("example"):
        extra = Path(spec["example"])
        json.loads(extra.read_text("utf-8"))
        shutil.copyfile(extra, assets / extra.name)
    index = {p.relative_to(payload).as_posix(): sha(p) for p in sorted(payload.rglob("*")) if p.is_file()
             and p.parent in (packages, assets)}
    (payload / "checksums.json").write_text(json.dumps(index, indent=2) + "\n", encoding="utf8")
    print(f"Verified {group}:{artifact}:{version}, {len(classes)} runtime classes, {len(jars)} JARs")


def verify_payload():
    require(repo == os.environ["GITHUB_REPOSITORY"], "Wrong publication repository")
    index = json.loads((payload / "checksums.json").read_text())
    actual = {p.relative_to(payload).as_posix(): sha(p) for p in payload.rglob("*") if p.is_file()
              and p.parent in (packages, assets)}
    require(index == actual, "Payload changed after the build")
    require({p.name for p in packages.iterdir()} == set(jars + [pom]), "Package file list changed")
    require(sha(assets / runtime) == sha(packages / jars[0]), "Release and Maven binaries differ")
    validate_jar(assets / runtime)


def gh(*args):
    return subprocess.check_output(["gh", *args], text=True)


def existing_runtime():
    # First publication of a shipping version: preserve the bytes already installed by players.
    rel = json.loads(gh("api", f"repos/{repo}/releases/tags/{tag}"))
    require(not rel["draft"], "Unpublished tag")
    entry, = [f for f in rel["assets"] if f["name"] == runtime]
    with tempfile.TemporaryDirectory() as tmp:
        gh("release", "download", tag, "--repo", repo, "--pattern", runtime, "--dir", tmp)
        previous = Path(tmp) / runtime
        require("sha256:" + sha(previous) == entry["digest"], "GitHub Release digest mismatch")
        require(validate_jar(previous) == validate_jar(assets / runtime), "Game class inventory changed")
        shutil.copyfile(previous, packages / jars[0])
        print("Bootstrapping from the verified release binary", runtime, sha(previous))


def download(repository, relative, dest):
    import base64
    import time
    import urllib.error
    import urllib.request

    class StrictRedirect(urllib.request.HTTPRedirectHandler):
        # A signed CDN URL must never receive the Packages token.
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            require(newurl.startswith("https://"), "Insecure package redirect")
            result = super().redirect_request(req, fp, code, msg, headers, newurl)
            if result:
                result.remove_header("Authorization")
            return result

    user = os.environ.get("LAB_PACKAGES_USER") or os.environ["GITHUB_ACTOR"]
    token = os.environ.get("LAB_PACKAGES_TOKEN") or os.environ["GITHUB_TOKEN"]
    cred = base64.b64encode(f"{user}:{token}".encode()).decode()
    request = urllib.request.Request(f"https://maven.pkg.github.com/{repository}/{relative}")
    request.add_unredirected_header("Authorization", "Basic " + cred)
    for count in range(4):
        try:
            with urllib.request.build_opener(StrictRedirect).open(request, timeout=90) as response:
                dest.parent.mkdir(parents=True, exist_ok=True)
                with dest.open("wb") as output:
                    shutil.copyfileobj(response, output)
            return True
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return False
            if error.code not in (429, 500, 502, 503, 504) or count == 3:
                raise SystemExit(f"{repository} {relative} HTTP {error.code}. Check package access.") from None
        except OSError:
            if count == 3:
                raise SystemExit(f"Could not read {repository} {relative}") from None
        time.sleep(2 ** count)


def publish():
    verify_payload()
    if os.environ["GITHUB_REF_TYPE"] == "tag":
        require(os.environ["GITHUB_REF_NAME"] == tag, "Release tag mismatch")
    else:
        require(os.environ["GITHUB_EVENT_NAME"] == "workflow_dispatch" and
                os.environ["GITHUB_REF_NAME"] == os.environ["DEFAULT_BRANCH"], "Untrusted bootstrap")
        existing_runtime()
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)

        def verify_upload():
            for name in jars + [pom]:
                received = root / name
                require(download(repo, path + "/" + name, received), "Missing remote asset " + name)
                require(sha(packages / name) == sha(received), "Published Maven digest mismatch " + name)
                print("Verified published file", name, sha(received))

        # Never delete or replace an existing coordinate.
        if download(repo, path + "/" + pom, root / pom):
            return verify_upload()
        settings = root / "settings.xml"
        settings.write_text("<settings><servers><server><id>github</id>"
                            "<username>${env.GITHUB_ACTOR}</username>"
                            "<password>${env.GITHUB_TOKEN}</password>"
                            "</server></servers></settings>", encoding="utf8")
        subprocess.run(["mvn", "-B", "-ntp", "-s", str(settings),
                        "org.apache.maven.plugins:maven-deploy-plugin:3.1.4:deploy-file",
                        "-DrepositoryId=github", "-Durl=https://maven.pkg.github.com/" + repo,
                        "-Dfile=" + str(packages / jars[0]), "-DpomFile=" + str(packages / pom),
                        "-Dfiles=" + ",".join(str(packages / j) for j in jars[1:]),
                        "-Dtypes=" + ",".join("jar" for _ in classifier),
                        "-Dclassifiers=" + ",".join(classifier), "-DretryFailedDeploymentCount=3"],
                       check=True)
        verify_upload()


def release():
    verify_payload()
    require(os.environ["GITHUB_REF_TYPE"] == "tag" and os.environ["GITHUB_REF_NAME"] == tag,
            "Releases require a version tag")
    title = spec["name"].replace("'", "’") + " " + version
    files = sorted(assets.iterdir())
    changelog = Path("docs/releases") / (version + ".md")
    if changelog.is_file():
        body = changelog.read_text("utf-8").strip()
        require("## English" in body and "## 简体中文" in body, "Both release languages are required")
    else:
        page = f"https://github.com/{repo}/tree/{tag}"
        body = (f"## English\n\n{title} for Minecraft 1.20.1 Forge. "
                f"Replace the previous JAR in `mods` with `{runtime}`. "
                f"See the [README]({page}#readme) for dependencies.\n\n"
                f"## 简体中文\n\n{title} 适用于 Minecraft 1.20.1 Forge。"
                f"请在 `mods` 中用 `{runtime}` 替换旧版。"
                f"所需依赖见[中文说明]({page}/README.zh-CN.md)。")
    notes = (body + "\n\n## SHA-256\n\n```text\n"
             + "".join(f"{sha(f)}  {f.name}\n" for f in files) + "```\n")
    gh("release", "create", tag, "--repo", repo, "--verify-tag", "--draft", "--title", title,
       "--notes", notes, *map(str, files))
    result = json.loads(gh("release", "view", tag, "--repo", repo, "--json", "databaseId,isDraft"))
    require(result["isDraft"], "Unexpected release state")
    current = json.loads(gh("api", f"repos/{repo}/releases/{result['databaseId']}"))
    require({a["name"]: a["digest"] for a in current["assets"]} ==
            {f.name: "sha256:" + sha(f) for f in files}, "GitHub Release asset mismatch")
    print(gh("release", "edit", tag, "--repo", repo, "--draft=false"))


if __name__ == "__main__":
    {"check-tag": check_release_tag, "verify": verify, "publish": publish, "release": release}[sys.argv[1]]()
