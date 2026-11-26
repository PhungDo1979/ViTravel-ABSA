"""Automatic first-pass scope decision for a video. Reviewers override via videos.scope_reviewed_by."""
import re
import unicodedata

RULE_VERSION = "geo-v2"  # v2: 6 destinations; >1 destination (any region) -> review


def _norm(s):
    return unicodedata.normalize("NFC", s).lower()


def _has(text, phrase):
    # Whole-word match on lowercased NFC text. Aliases list accented and unaccented forms
    # explicitly; no diacritic folding, so "hue" never matches the name "Huệ".
    return re.search(r"(?<!\w)" + re.escape(_norm(phrase)) + r"(?!\w)", text) is not None


def _match(text, dests):
    return sorted(d["id"] for d in dests if any(_has(text, a) for a in d["aliases"]))


def decide(title, description, tags, dests, travel_terms):
    """Return (decision, regions, destination_ids, reason).

    Guideline 2.2: a video needs exactly one primary destination, so >1 match (even in one
    region) goes to review as multi_destination. Title wins: descriptions often carry hashtag
    lists of many places, which would otherwise send most videos to review.
    """
    title_n = _norm(title or "")
    rest_n = _norm((description or "") + "\n" + " ".join(tags or []))
    matched, src = _match(title_n, dests), "title"
    if not matched:
        matched, src = _match(rest_n, dests), "description"
    region_of = {d["id"]: d["region"] for d in dests}
    regions = sorted({region_of[m] for m in matched})
    if not matched:
        return "uncertain", regions, matched, "no_destination_match"
    if len(matched) > 1:
        return "multi_destination", regions, matched, f"multiple_destinations_{src}"
    if not any(_has(title_n + "\n" + rest_n, t) for t in travel_terms):
        return "uncertain", regions, matched, "no_travel_term"
    return "in_scope", regions, matched, f"alias_{src}"
