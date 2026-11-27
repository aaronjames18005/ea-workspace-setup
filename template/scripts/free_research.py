import argparse
import html
import re
import sys
import urllib.parse
import urllib.request

UA = {"User-Agent": "Mozilla/5.0"}
DDG = "https://lite.duckduckgo.com/lite/?q="
JINA = "https://r.jina.ai/"


def fetch(url, timeout=25):
    request = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read(400000).decode("utf-8", "ignore")


def clean(value):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", value))).strip()


def search(query, count):
    page = fetch(DDG + urllib.parse.quote(query))
    results = []
    for block in re.findall(r"<a\b[^>]*class=['\"]result-link['\"][^>]*>.*?</a>", page, re.S | re.I):
        href_match = re.search(r"href=[\"']([^\"']+)[\"']", block)
        if not href_match:
            continue
        raw = html.unescape(href_match.group(1))
        parsed = urllib.parse.urlparse("https:" + raw if raw.startswith("//") else raw)
        target = urllib.parse.parse_qs(parsed.query).get("uddg", [raw])[0]
        title = clean(re.sub(r"^.*?>", "", block, count=1).replace("</a>", ""))
        results.append((title, target))
        if len(results) >= count:
            break
    snippets = [clean(item) for item in re.findall(r"<td\b[^>]*class=['\"]result-snippet['\"][^>]*>(.*?)</td>", page, re.S | re.I)]
    return [(title, url, snippets[i] if i < len(snippets) else "") for i, (title, url) in enumerate(results)]


def read_page(url):
    try:
        return clean(fetch(JINA + url))
    except Exception as error:
        return "Could not read page: " + type(error).__name__


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("query")
    parser.add_argument("--results", type=int, default=8)
    parser.add_argument("--pages", type=int, default=2)
    parser.add_argument("--out")
    args = parser.parse_args()
    lines = ["# Free research: " + args.query, "", "## Search results", ""]
    results = search(args.query, args.results)
    if not results:
        lines.append("No results returned. Try a simpler query.")
    for index, (title, url, snippet) in enumerate(results, 1):
        lines.append(str(index) + ". " + title)
        lines.append("   " + url)
        if snippet:
            lines.append("   " + snippet)
        lines.append("")
    if args.pages:
        lines.extend(["## Page text", ""])
        for title, url, _ in results[: args.pages]:
            lines.append("### " + title)
            lines.append(url)
            lines.append(read_page(url)[:4000])
            lines.append("")
    output = "\n".join(lines)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as handle:
            handle.write(output)
        print("Saved " + args.out)
    else:
        print(output)


if __name__ == "__main__":
    main()
