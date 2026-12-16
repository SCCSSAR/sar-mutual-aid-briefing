#!/usr/bin/env python3
"""Pull the live inputs for a mutual aid briefing: forecast, alerts, forecaster discussion, roads, drive time.

Usage:
    python3 fetch_conditions.py "<mission folder>"

Reads the "conditions" block and each day's "iso_date" from mission.json:

    "conditions": {
      "icp":    [39.0, -106.0],              # staging / ICP
      "valley": [39.0, -105.0],              # nearest valley town, for the "valley" temp
      "origin": [39.5, -105.0],              # your team's meet point (references/team.md)
      "hours":  ["0800", "1200", "1600"],     # briefing, midday, hard stop
      "routes": [180, 152, 99],              # Caltrans route numbers on the way (California only; [] elsewhere)
      "keywords": ["fog", "snow", "ice", "freez", "wind", "chain"]
    }

Prints a markdown summary and saves a copy to <mission folder>/sources/conditions-<stamp>.md,
so every number on the briefing can be traced to what the source said and when.

Only the ICP, valley and origin coordinates leave this machine. Never put subject or
member details in the config. Stdlib only.
"""
import datetime as dt
import html
import json
import os
import pathlib
import re
import sys
import time
import urllib.parse
import urllib.request

# NWS asks every caller to identify itself with contact details. Set SAR_BRIEFING_CONTACT
# to a team address (never a personal one) so NWS can reach you if a request misbehaves.
UA_NWS = f"sar-mutual-aid-briefing (contact: {os.environ.get('SAR_BRIEFING_CONTACT', 'none')})"
UA_WEB = "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/605.1.15 (KHTML, like Gecko) Safari/605.1.15"


# Every host this script reads. Some URLs come from NWS responses, so check each one,
# and each redirect, before fetching: urllib would otherwise follow any scheme,
# file:// included, and what it reads is saved to sources/.
ALLOWED_HOSTS = {"api.weather.gov", "roads.dot.ca.gov", "router.project-osrm.org"}


def check_url(url):
    u = urllib.parse.urlsplit(url)
    if u.scheme != "https" or u.hostname not in ALLOWED_HOSTS:
        raise ValueError(f"refusing to fetch {url!r}: https to {', '.join(sorted(ALLOWED_HOSTS))} only")


class _AllowlistRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        check_url(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


_OPENER = urllib.request.build_opener(_AllowlistRedirect)


def get(url, ua=UA_NWS, accept="application/geo+json", tries=3):
    check_url(url)
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept": accept})
            with _OPENER.open(req, timeout=30) as r:
                return r.read().decode("utf-8", "replace")
        except ValueError:  # a redirect off the allowlist; retrying cannot fix it
            raise
        except Exception as e:  # Caltrans resets connections; NWS 500s now and then
            last = e
            time.sleep(2 * (i + 1))
    raise RuntimeError(f"{url}: {type(last).__name__}: {last}")


def getj(url):
    return json.loads(get(url))


def section(title, body):
    return f"## {title}\n\n{body.strip()}\n"


def forecast(icp, valley, dates, hours, keywords):
    out = []
    pt = getj(f"https://api.weather.gov/points/{icp[0]:.4f},{icp[1]:.4f}")["properties"]
    office = pt["gridId"]
    rel = pt.get("relativeLocation", {}).get("properties", {})
    daily = getj(pt["forecast"])["properties"]
    hourly = getj(pt["forecastHourly"])["properties"]
    elev_m = daily.get("elevation", {}).get("value")
    elev = f"{elev_m * 3.281:,.0f} ft" if elev_m is not None else "unknown"
    out.append(section("Forecast point",
        f"- NWS office {office}, grid {pt['gridX']},{pt['gridY']}, near {rel.get('city', '?')}, {rel.get('state', '?')}\n"
        f"- Grid elevation {elev}\n- Forecast issued {daily.get('updateTime') or daily.get('generatedAt')}"))

    rows = ["| Date | " + " | ".join(hours) + " |", "|---" * (len(hours) + 1) + "|"]
    for d in dates:
        cells = []
        for h in hours:
            want = f"{d}T{h[:2]}:"
            p = next((p for p in hourly["periods"] if p["startTime"].startswith(want)), None)
            if p:
                pop = (p.get("probabilityOfPrecipitation") or {}).get("value") or 0
                cells.append(f"{p['temperature']}°{p['temperatureUnit']}, {p['shortForecast']}, wind {p['windSpeed']}, {pop}% precip")
            else:
                cells.append("not in hourly range")
        rows.append(f"| {d} | " + " | ".join(cells) + " |")
    out.append(section("ICP hourly at the briefing's clock times", "\n".join(rows)))

    eve = (dt.date.fromisoformat(min(dates)) - dt.timedelta(days=1)).isoformat()
    lines = [f"- **{p['name']}** ({p['startTime'][:10]}): {p['detailedForecast']}"
             for p in daily["periods"]
             if p["startTime"][:10] in dates or (p["startTime"][:10] == eve and not p["isDaytime"])]
    out.append(section("ICP forecast text (night before through each day)", "\n".join(lines) or "none in range"))

    if valley:
        vpt = getj(f"https://api.weather.gov/points/{valley[0]:.4f},{valley[1]:.4f}")["properties"]
        vd = getj(vpt["forecast"])["properties"]["periods"]
        vrel = vpt.get("relativeLocation", {}).get("properties", {}).get("city", "valley")
        vl = [f"- {p['name']} ({p['startTime'][:10]}): high {p['temperature']}°{p['temperatureUnit']}, {p['shortForecast']}"
              for p in vd if p["isDaytime"] and p["startTime"][:10] in dates]
        out.append(section(f"Valley ({vrel}) daytime highs", "\n".join(vl) or "none in range"))

    alerts = getj(f"https://api.weather.gov/alerts/active?point={icp[0]:.4f},{icp[1]:.4f}")["features"]
    al = [f"- {a['properties']['event']}: {a['properties']['headline']}" for a in alerts]
    out.append(section("Active alerts at the ICP", "\n".join(al) or "None."))

    try:
        idx = getj(f"https://api.weather.gov/products/types/AFD/locations/{office}")
        prod = getj(idx["@graph"][0]["@id"])
        text = prod["productText"]
        paras = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", text)]
        kw = re.compile("|".join(map(re.escape, keywords)), re.I)
        hits = [p[:700] + ("..." if len(p) > 700 else "") for p in paras if kw.search(p) and len(p) > 60]
        body = f"Issued {prod.get('issuanceTime')}. Paragraphs mentioning {', '.join(keywords)}:\n\n" + \
               "\n\n".join(f"> {h}" for h in hits[:10])
        out.append(section(f"Forecaster discussion ({office} AFD)", body if hits else "No paragraphs matched."))
    except Exception as e:
        out.append(section("Forecaster discussion", f"FAILED: {e}"))
    return out


def roads(routes):
    out = []
    for r in routes:
        try:
            raw = get(f"https://roads.dot.ca.gov/roadscell.php?roadnumber={r}", ua=UA_WEB, accept="text/html")
            txt = html.unescape(re.sub(r"<[^>]+>", "\n", raw))
            txt = "\n".join(l.strip() for l in txt.splitlines() if l.strip())
            start = txt.find(f"SR {r}") if f"SR {r}" in txt else txt.find(str(r))
            out.append(f"### Route {r}\n\n```\n{txt[max(start, 0):max(start, 0) + 1500]}\n```")
        except Exception as e:
            out.append(f"### Route {r}\n\nFAILED: {e}")
    return [section("Caltrans road conditions (roads.dot.ca.gov)", "\n\n".join(out))]


def drive(origin, icp):
    try:
        j = json.loads(get(f"https://router.project-osrm.org/route/v1/driving/{origin[1]},{origin[0]};{icp[1]},{icp[0]}?overview=false",
                           ua=UA_NWS, accept="application/json"))
        rt = j["routes"][0]
        return [section("Drive time (OSRM, free-flow)",
            f"- {rt['distance'] / 1609.34:,.0f} mi, {rt['duration'] / 3600:.2f} h with no traffic, fog, ice or stops.\n"
            "- Free-flow is a floor, not an estimate. Prefer the prior teams' real times from Slack (roll, arrive, home safe).")]
    except Exception as e:
        return [section("Drive time", f"FAILED: {e}")]


def main(folder):
    folder = pathlib.Path(folder).expanduser().resolve()
    m = json.loads((folder / "mission.json").read_text())
    c = m["conditions"]
    dates = [d["iso_date"] for d in m["days"]]
    stamp = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    parts = [f"# Conditions pulled {stamp} (local)\n\nDays: {', '.join(dates)}\n"]
    parts += forecast(c["icp"], c.get("valley"), dates, c.get("hours", ["0800", "1200", "1600"]),
                      c.get("keywords", ["fog", "snow", "ice", "freez", "wind", "chain"]))
    parts += roads(c.get("routes", []))
    if c.get("origin"):
        parts += drive(c["origin"], c["icp"])
    md = "\n".join(parts)
    src = folder / "sources"
    src.mkdir(exist_ok=True)
    path = src / f"conditions-{dt.datetime.now().strftime('%Y-%m-%d-%H%M')}.md"
    path.write_text(md)
    print(md)
    print(f"\nSaved: {path}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
