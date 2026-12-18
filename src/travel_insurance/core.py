"""ARA 1818 Travel Insurance Notebook core: coverage score, value, gap flags."""
DEMO_POLICIES = [{'name': 'Aurora Shield Plus', 'premium': 189, 'medical': 500000, 'baggage': 3000, 'cancellation': 10000, 'deductible': 0, 'assistance': True}, {'name': 'Budget Trip Basic', 'premium': 59, 'medical': 50000, 'baggage': 800, 'cancellation': 1500, 'deductible': 250, 'assistance': False}, {'name': 'Nomad Care Annual', 'premium': 320, 'medical': 250000, 'baggage': 2000, 'cancellation': 5000, 'deductible': 100, 'assistance': True}, {'name': 'Family Voyage', 'premium': 240, 'medical': 300000, 'baggage': 4000, 'cancellation': 8000, 'deductible': 50, 'assistance': True}, {'name': 'Backpacker Lite', 'premium': 95, 'medical': 100000, 'baggage': 1200, 'cancellation': 2500, 'deductible': 500, 'assistance': True}]
MIN_MEDICAL = 100000

def score(p):
    s = (min(p["medical"], 500000) / 500000 * 40 + min(p["baggage"], 3000) / 3000 * 15
         + min(p["cancellation"], 10000) / 10000 * 20
         + max(0.0, 15 - p["deductible"] / 500 * 15) + (10 if p["assistance"] else 0))
    return round(max(0.0, min(100.0, s)), 1)

def flags(p, min_medical=MIN_MEDICAL):
    f = []
    if p["medical"] < min_medical: f.append("low_medical")
    if not p["assistance"]: f.append("no_assistance")
    if p["deductible"] > 250: f.append("high_deductible")
    if p["baggage"] < 1000: f.append("thin_baggage")
    return f

def analyze(policies, min_medical=MIN_MEDICAL):
    if not policies: raise ValueError("no policies")
    cards = []
    for p in policies:
        sc = score(p)
        value = round(sc / p["premium"] * 100, 1) if p["premium"] else 0.0
        cards.append({
            "name": p["name"], "score": sc, "price": p["premium"],
            "headline": "medical %s · premium %s · value %s" % (p["medical"], p["premium"], value),
            "metrics": [["premium", str(p["premium"])], ["medical", str(p["medical"])],
                        ["baggage", str(p["baggage"])], ["cancellation", str(p["cancellation"])],
                        ["deductible", str(p["deductible"])],
                        ["assistance", "yes" if p["assistance"] else "no"], ["value", str(value)]],
            "flags": flags(p, min_medical)})
    cards.sort(key=lambda c: -c["score"])
    meeting = [p for p in policies if p["medical"] >= min_medical]
    best = max(meeting, key=score)["name"] if meeting else cards[0]["name"]
    return {"agente": "ara1818", "cards": cards, "checklist": [],
            "extra": [["cheapest", min(policies, key=lambda p: p["premium"])["name"]],
                      ["meeting", "%d/%d" % (len(meeting), len(policies))]],
            "summary": {"count": len(cards), "best": best,
                        "avg_score": round(sum(c["score"] for c in cards) / len(cards), 1)}}

def demo():
    return analyze([dict(p) for p in DEMO_POLICIES])

def grafico_svg(result=None):
    r = result or demo()
    bars = []
    for i, c in enumerate(r["cards"]):
        y = 70 + i * 56; wdt = round(c["score"] * 5.2, 1)
        bars.append('<text x="24" y="%d" fill="#e8f5ef" font-size="17">%s</text>'
                    '<rect x="24" y="%d" width="%s" height="22" rx="11" fill="#34d399"/>'
                    '<text x="%s" y="%d" fill="#ffffff" font-size="16" font-weight="bold">%s</text>'
                    % (y, c["name"], y + 8, wdt, 36 + wdt, y + 25, c["score"]))
    h = 90 + len(r["cards"]) * 56
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 %d" width="640" height="%d">'
            '<rect width="640" height="%d" rx="24" fill="#0a0f14"/>'
            '<text x="24" y="42" fill="#ffffff" font-size="24" font-weight="bold">ARA 1818 · coverage score</text>'
            '%s</svg>\n') % (h, h, h, "".join(bars))
