"""Ghép các export CVAT riêng của nhóm Day 22 theo phạm vi đã phân công."""

from __future__ import annotations

import argparse
from pathlib import Path
from xml.etree.ElementTree import Element, ElementTree, SubElement
from xml.etree.ElementTree import ParseError

from defusedxml import ElementTree as SafeXML
from defusedxml.common import DefusedXmlException

from oms_lab.normalize import load_manifest_by_name
from oms_lab.pack import work_image_name, work_pack_class


PARTS = {
    "oms": {
        "kien": range(1, 6),
        "khanh": range(6, 11),
        "diep": range(11, 16),
        "bao": range(16, 21),
    },
    "pose": {"khanh": (1, 3, 4, 5), "diep": (8, 9, 13, 20)},
}


def read_images(source: Path, manifest: dict) -> dict[str, Element]:
    root = SafeXML.parse(source, forbid_dtd=True).getroot()
    if root.tag != "annotations" or root.findtext("version") != "1.1" or root.find("track") is not None:
        raise ValueError(f"{source}: cần export CVAT for images 1.1")

    images = {}
    for image in root.findall("image"):
        name = image.get("name")
        if name not in manifest:
            raise ValueError(f"{source}: ảnh {name!r} nằm ngoài gói đã cài")
        if name in images:
            raise ValueError(f"{source}: lặp ảnh {name}")
        images[name] = image
    return images


def merge_exports(folder: Path, kind: str, class_name: str, manifest: dict) -> ElementTree:
    chosen = {}
    shape = {"oms": "box", "pose": "skeleton"}[kind]
    for member, indexes in PARTS[kind].items():
        source = folder / f"{kind}_{member}.xml"
        images = read_images(source, manifest)
        for index in indexes:
            name = work_image_name(class_name, index)
            if name not in images:
                raise ValueError(f"{source}: thiếu ảnh được giao {name}")
            image = images[name]
            expected = manifest[name]
            if any(image.get(key) != str(expected[key]) for key in ("width", "height")):
                raise ValueError(f"{source}: kích thước {name} không khớp manifest")
            if any(annotation.tag != shape for annotation in image):
                raise ValueError(f"{source}: {name} có nhãn không thuộc tệp {kind}")
            chosen[name] = image

    expected_names = {name for name, row in manifest.items() if kind == "oms" or row["pose_required"] is True}
    if chosen.keys() != expected_names:
        raise ValueError(f"phạm vi {kind} của nhóm không khớp manifest")

    merged = Element("annotations")
    SubElement(merged, "version").text = "1.1"
    for frame_id, name in enumerate(sorted(chosen)):
        image = chosen[name]
        image.set("id", str(frame_id))
        merged.append(image)
    return ElementTree(merged)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("before", "after"))
    args = parser.parse_args()
    folder = Path("work/team_exports") / args.phase
    output = Path("exports") / args.phase

    try:
        manifest_file = Path("qc/pack_manifest.jsonl")
        if not manifest_file.is_file():
            raise ValueError(f"thiếu {manifest_file}, hãy cài gói của lớp trước")
        manifest = load_manifest_by_name(manifest_file)
        class_name = work_pack_class(set(manifest))
        merged = {kind: merge_exports(folder, kind, class_name, manifest) for kind in PARTS}
        output.mkdir(parents=True, exist_ok=True)
        for kind, tree in merged.items():
            target = output / f"{kind}.xml"
            tree.write(target, encoding="utf-8", xml_declaration=True)
            print(f"{target}: {len(tree.getroot().findall('image'))} ảnh")
    except (OSError, ValueError, ParseError, DefusedXmlException) as exc:
        parser.exit(1, f"Ghép XML: {exc}\n")


if __name__ == "__main__":
    main()
