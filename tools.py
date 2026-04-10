import requests
from agent_framework import tool


MASTERS_SCORES_URL = "https://www.masters.com/en_US/scores/feeds/2026/scores.json"


HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "application/json",
}


@tool(description="Get the current leaderboard and scores for the 2026 Masters Tournament at Augusta National.")
def get_masters_scores() -> str:
    resp = requests.get(MASTERS_SCORES_URL, headers=HEADERS, timeout=15)
    resp.raise_for_status()
    data = resp.json()["data"]

    current_round = data.get("currentRound", "?")
    players = data.get("player", [])

    # Sort by sort_order (already ordered by position in the feed)
    lines = [f"2026 Masters Tournament — Round {current_round}\n"]

    has_scores = False
    for p in players[:20]:  # top 20
        pos = p.get("pos") or "-"
        name = p.get("full_name", "Unknown")
        to_par = p.get("topar") or "E"
        total = p.get("total") or "-"
        today = p.get("today") or "-"
        thru = p.get("thru") or "-"

        if total != "-":
            has_scores = True

        amateur = " (a)" if p.get("amateur") else ""
        lines.append(f"{pos:>4}  {name}{amateur:<25}  To Par: {to_par:>4}  Total: {total:>4}  Today: {today:>4}  Thru: {thru}")

    if not has_scores:
        lines.append("\nThe tournament has not started yet. Showing tee times:")
        lines = [lines[0], lines[-1], ""]
        for p in players[:20]:
            name = p.get("full_name", "Unknown")
            tee_time = p.get("teetime", "TBD")
            country = p.get("countryName", "")
            amateur = " (a)" if p.get("amateur") else ""
            lines.append(f"  {name}{amateur} — {country} — Tee Time: {tee_time}")

    return "\n".join(lines)
