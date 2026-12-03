"""Archive and compare two exact UTF-8 prompt bodies in an existing node's local history."""
import argparse
import hashlib
import json
import os
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4


def digest(data):
    return hashlib.sha256(data).hexdigest()


def archive_body(directory, path):
    data = path.read_bytes()
    data.decode("utf-8")  # Verify encoding, preserve bytes including line endings.
    if not data.strip():
        raise ValueError(f"Empty prompt: {path.name}")
    key = digest(data)
    target = directory / f"{key}.md"
    if not target.exists():
        with tempfile.NamedTemporaryFile(dir=directory, delete=False) as tmp:
            tmp.write(data)
            temp = Path(tmp.name)
        try:
            # Both writers of this digest have identical bytes. Publish a complete file.
            if not target.exists():
                os.replace(temp, target)
        finally:
            temp.unlink(missing_ok=True)
    if digest(target.read_bytes()) != key:
        raise ValueError(f"Archived body does not match its digest: {target.name}")
    return key


def config_digests(path):
    if path is None:
        return {}
    config = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(config, dict):
        raise ValueError("Configuration input must be a JSON object by comparison domain")
    return {
        key: digest(json.dumps(value, sort_keys=True, ensure_ascii=False,
                               allow_nan=False, separators=(",", ":")).encode("utf-8"))
        for key, value in config.items() if value is not None
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--node-dir", required=True, type=Path)
    parser.add_argument("--baseline", required=True, type=Path)
    parser.add_argument("--candidate", type=Path, help="Omit to snapshot the baseline before editing")
    parser.add_argument("--source", required=True, choices=("local", "online-readback"))
    parser.add_argument("--base-config", type=Path)
    parser.add_argument("--candidate-config", type=Path)
    args = parser.parse_args()
    before = config_digests(args.base_config)
    after = config_digests(args.candidate_config)
    versions = args.node_dir / "versions"
    versions.mkdir(parents=True, exist_ok=True)
    base = archive_body(versions, args.baseline)
    if args.candidate is None:
        print(versions / f"{base}.md")
        return
    candidate = archive_body(versions, args.candidate)
    runs = args.node_dir / "reviews"
    runs.mkdir(exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    report = runs / f"{stamp}-{uuid4().hex[:12]}.md"
    lines = ["# 话术修改对照", "", f"基线来源：{args.source}",
             f"基线：[正文](../versions/{base}.md)",
             f"候选：[正文](../versions/{candidate}.md)", "", "## 配置比较", ""]
    for key in sorted(before.keys() | after.keys()):
        state = ("未知" if key not in before or key not in after else
                 "一致" if before[key] == after[key] else "变化")
        lines.append(f"- {key}：{state}。基线 {before.get(key, '未知')}，候选 {after.get(key, '未知')}。")
    if not before and not after:
        lines.append("未提供可比较的配置。")
    lines.extend(["", "## 业务对照", "", "待填写修改目的、实质差异、用例编号、预期、两版观察及证据来源。",
                  "模型行为与线上写入状态尚未验证。", ""])
    with report.open("x", encoding="utf-8", newline="\n") as out:
        out.write("\n".join(lines))
    print(report)


if __name__ == "__main__":
    main()
