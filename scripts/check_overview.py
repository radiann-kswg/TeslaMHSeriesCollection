"""Check the public TESLA catalog. Only --apply writes derived files."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import re
from urllib.parse import urldefrag, urlsplit

ROOT = Path(__file__).resolve().parents[1]
MASTER = "overview/tesla_mh_series_ic_overview.json"
COLLECTIONS = {"7400_series_ic_overview.json": "7400SeriesCollection",
               "4000_series_ic_overview.json": "4000SeriesCollection",
               "various_dip_series_ic_overview.json": "VariousDIPSeriesCollection"}
PRICE = r"\d\s*(?:Kč|CZK|₽|EUR|USD|[$€¥])"  # 販売店の表示価格は公開根拠に載せない
STATUS = {"catalog-function": "機能掲載", "catalog-number": "番号掲載",
          "planned": "計画", "preliminary": "予備資料", "announcement": "予告",
          "grouped": "併記", "research-lead": "二次情報"}


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8-sig"))


def dump(data):
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def collection(key):
    if re.fullmatch(r"74x[0-9]+[A-Z]*", key):
        return "7400SeriesCollection"
    if re.fullmatch(r"4[0-9]{3,4}", key):
        return "4000SeriesCollection"
    if key in {"8205", "8212", "8214", "8216", "8228", "8238"}:
        return "VariousDIPSeriesCollection"
    raise ValueError(f"unknown target: {key}")


def unique(items):
    by_part = {row["PartNumber"]: row for row in items}
    if len(by_part) != len(items):
        raise ValueError("duplicate PartNumber")
    return by_part


def check_catalog_offer(part, proof):
    """Match the shop's product path to the exact TESLA part."""
    source = urlsplit(proof["Source"])
    key = re.escape(part.lower())
    shops = {
        "www.soucastka.cz": rf"/{key}(?:-.*)?",
        "www.kondik.cz": rf"/io-{key}/",
        "mkompleks.ru": rf"/brand/product/{key}-\d+-[a-f0-9]+",
    }
    if source.hostname not in shops and "PackageSource" not in proof:
        return  # Legacy offers state the DIL package on the sales page.
    path = shops.get(source.hostname)
    if (source.scheme != "https" or not path or not proof.get("PackageSource")
            or not re.fullmatch(path, source.path)):
        raise ValueError(f"{part}: check offer and catalog package")


def validate(rows, books, evidence, external):
    parts = unique(rows)
    ratings = set(read("schemas/rarity.enum.json")["enum"]) | {""}
    if not parts or list(parts) != sorted(parts) or evidence.keys() - parts.keys():
        raise ValueError("check master order and evidence keys")
    missing = set()
    for part, row in parts.items():
        if not re.fullmatch(r"MH[A-Z0-9]+(?:/[A-Z0-9]+)?", part):
            raise ValueError(part)
        if not re.fullmatch(r"\d\d_[a-z_]+", row["Category"]):
            raise ValueError(f"{part}: category")
        status = row["Verification"]
        urls = row["Sources"]
        if status not in STATUS or not urls or len(urls) != len(set(urls)):
            raise ValueError(f"{part}: verification or sources")
        if not all(url.startswith("https://") for url in urls):
            raise ValueError(f"{part}: URL")
        book, page = urldefrag(urls[0])
        if status != "research-lead" and (book not in books or not re.fullmatch("page=[1-9][0-9]*", page)):
            raise ValueError(f"{part}: primary source")
        proof = evidence.get(part, {})
        rating = row["Rarity"]
        if rating not in ratings or rating != proof.get("Rarity", ""):
            raise ValueError(f"{part}: rarity evidence mismatch")
        if proof and not all(proof.get(k) for k in ("Source", "CheckedOnJST", "Reason")):
            raise ValueError(f"{part}: incomplete evidence")
        if "UnitPrice" in proof or re.search(PRICE, proof.get("Reason", "")):
            raise ValueError(f"{part}: shop prices are not published")
        if "PackageSource" in proof or rating in ("SuperRare", "ManiacRare(SSR)"):
            if (status != "catalog-function" or proof.get("Package") != row["Package"]
                    or proof.get("PackageSource") != urls[0]):
                raise ValueError(f"{part}: check catalog package")
        if rating == "LegendaryNerd(LU)" and not proof.get("RouteSource", "").startswith("https://"):
            raise ValueError(f"{part}: missing route evidence")
        if rating in ("Rare", "SuperRare", "LegendaryNerd(LU)"):
            case = re.fullmatch(r"DIL-([1-9]\d*)", proof.get("Package", ""))
            if (not case or int(case[1]) != row.get("Pins", int(case[1]))
                    or not re.fullmatch(r">?[1-9]\d*", proof.get("DisplayedQuantity", ""))):
                raise ValueError(f"{part}: check package and stock")
            check_catalog_offer(part, proof)
        if rating == "ManiacRare(SSR)":
            source = urlsplit(proof["Source"])
            other = urlsplit(proof.get("AdditionalSource", ""))
            host = {"sold-out": "www.soucastka.cz", "closed-auction": "aukro.cz"}.get(proof.get("EvidenceType"))
            if (not host or source.hostname != host or source.scheme != "https"
                    or not re.search(rf"\b{re.escape(part.lower())}\b", source.path)
                    or other.scheme != "https" or not other.hostname or other.hostname == host
                    or "DisplayedQuantity" in proof):
                raise ValueError(f"{part}: check unavailable listing and independent source")
        links = row["CompatiblePartNumbers"]
        other = row.get("ExternalNumbers", [])
        if len(set(links + other)) != len(links + other):
            raise ValueError(f"{part}: duplicate reference")
        if row["LogicNumber"] not in [part, *links, *other]:
            raise ValueError(f"{part}: logic number")
        for key in links:
            target = collection(key)
            if target in external and key not in external[target]:
                missing.add(f"{target}/{key}")
    if missing:
        raise ValueError("unresolved: " + ", ".join(sorted(missing)))


def rendered(rows, books, evidence):
    refs, sources = [], []
    categories, groups = defaultdict(list), defaultdict(list)
    index = ["# TESLA MH 型番一覧", "", "[番号別索引](checklist.md) · [資料区分](../README.md) · [査定](../docs/rarity.md)", "",
             "| 型番 | ロジック番号 | 機能 | 資料 | レア度 |", "|---|---|---|---|---|"]
    for row in rows:
        part, key = row["PartNumber"], row["LogicNumber"]
        status = STATUS[row["Verification"]]
        slug = part.replace("/", "_")
        link = f"[{part}](parts/{slug}/{slug}.md)"
        rating = row["Rarity"] or "未判定"
        function = row["Description_JP"]
        index.append(f"| {link} | {key} | {function} | {status} | {rating} |")
        categories[row["Category"]].append(row)
        groups[key].append(link)
        primary = []
        details = [f"# {part}　{function}", "",
                   f"レア度 **{rating}** · [型番一覧](../../index.md) · [番号別](../../checklist.md) · [査定](../../../docs/rarity.md)",
                   "", row["Description"], "",
                   f"- ロジック番号　{key}（{status}）",
                   f"- 分類　[{row['Category']}](../../../overview/categories/{row['Category']}.json)",
                   f"- 外形　{row['Package']}"]
        if row.get("Technology"):
            details.append("- 技術　" + row["Technology"])
        if row.get("CatalogYearNote"):
            details.append("- 資料中の年次注記　" + str(row["CatalogYearNote"]))
        if row.get("ComparisonNote"):
            details.append("- 対照の根拠　" + row["ComparisonNote"])
        for ref in row["CompatiblePartNumbers"]:
            if ref != key:
                groups[ref].append(link)
            target = collection(ref)
            refs.append(dict(PartNumber=part, Collection=target, GenericPartNumber=ref,
                             Relationship=f"機能・番号の比較候補（{status}）。交換可否は未確認",
                             Source=row["Sources"][0]))
            details.append(f"- 比較候補　[{ref}](https://github.com/radiann-kswg/{target}/tree/main/overview)（{target}）")
        for ref in row.get("ExternalNumbers", []):
            details.append(f"- 照合先未収録　{ref}")
        details.extend(["", "## 資料", ""])
        for url in row["Sources"]:
            book, anchor = urldefrag(url)
            if book in books:
                meta = books[book]
                label = f"{meta['DocumentId']}（{meta['Revision']}）PDF {anchor.removeprefix('page=')}頁"
                primary.append(dict(ExactPartNumber=part, Manufacturer="TESLA", **meta,
                                    Url=url, Notes=status))
            elif book.endswith("/service-chip-soviet-replacements-1983.pdf"):
                label = "WEMA 対照表（1983 年）PDF " + anchor.removeprefix("page=") + " 頁"
            else:
                label = "二次情報" if row["Verification"] == "research-lead" else "旧版からの参照（再確認待ち）"
            details.append(f"- [{label}]({url})")
        if primary:
            sources.append(dict(PartNumber=part, Sources=primary))
        if part in {"MH102", "MH103", "MHB192"}:
            details.append("- [構造資料](../../../structures/parts/README.md#" + part.lower() + ")")
        if part == "MH102":
            details.append("- [端子と電源条件](../../../docs/mh102.md)")
        if re.fullmatch(r"MH[57]4ALS(?:00|02|08|10|20|32|86)", part):
            details.append("- [ALS ゲート図](../../../structures/patterns/README.md)")
        if part in evidence:
            proof = evidence[part]
            label = {"sold-out": "欠品表示", "closed-auction": "終了済み出品"}.get(proof.get("EvidenceType"), "販売表示")
            details.extend(["", f"[{proof['CheckedOnJST']} の{label}]({proof['Source']})　{proof['Reason']}"])
            if "AdditionalSource" in proof:
                details.append(f"[別店の掲載]({proof['AdditionalSource']})")
        details.extend(["", "番号の一致だけではピン配置や電気的な互換性は確定できません。"])
        yield f"usage/parts/{slug}/{slug}.md", "\n".join(details) + "\n"
    for name, items in categories.items():
        yield f"overview/categories/{name}.json", dump(items)
    yield "overview/compatible_part_numbers.json", dump(refs)
    yield "datasheets/datasheet_sources.json", dump(sources)
    yield "usage/index.md", "\n".join(index) + "\n"
    reverse = ["# ロジック番号から引く", "", "[全型番](index.md) · [他系列への対応表](../overview/compatible_part_numbers.json)",
               "", "MH で始まるキーは独自番号です。独自番号に加え、他系列の比較番号からも引けます。各型番の資料区分は型番ページで確認してください。",
               "", "| 番号 | TESLA 型番 |", "|---|---|"]
    for key, links in sorted(groups.items()):
        reverse.append(f"| {key} | {', '.join(links)} |")
    yield "usage/checklist.md", "\n".join(reverse) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--crossref", nargs="+", default=[], type=Path)
    args = parser.parse_args()
    external = {COLLECTIONS[p.name]: unique(read(p.resolve())) for p in args.crossref}
    rows = read(MASTER)
    books = read("datasheets/catalogs.json")
    evidence = unique(read("docs/rarity-evidence.json"))
    validate(rows, books, evidence, external)
    outputs = dict(rendered(rows, books, evidence))
    stale = [p for folder, pattern in (("usage/parts", "*/*.md"), ("overview/categories", "*.json"))
             for p in (ROOT / folder).glob(pattern) if p.relative_to(ROOT).as_posix() not in outputs]
    if stale:
        raise ValueError(f"check obsolete outputs: {stale}")
    changed = []
    for name, content in outputs.items():
        path = ROOT / name
        if not path.exists() or path.read_text(encoding="utf-8") != content:
            changed.append(name)
            if args.apply:
                path.parent.mkdir(exist_ok=True, parents=True)
                path.write_text(content, encoding="utf-8", newline="\n")
    if changed and not args.apply:
        raise ValueError("regenerate with --apply: " + ", ".join(changed[:10]))
    print(f"{len(rows)} parts, {len(set(r['LogicNumber'] for r in rows))} logic numbers, "
          f"{sum(len(r['CompatiblePartNumbers']) for r in rows)} links, "
          f"{len(external)} external catalogs, {len(changed)} changed")


if __name__ == "__main__":
    try:
        main()
    except (KeyError, ValueError) as exc:
        raise SystemExit(str(exc)) from exc
