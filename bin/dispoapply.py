from urllib.parse import quote

BASE = "/servicesNS/nobody/SA-ThreatIntelligence/configs/conf-reviewstatuses"


def upsert(service, row):
    stanza = (row.get("stanza") or "").strip()
    if not stanza or not (stanza.startswith("disposition:") or stanza.isdigit()):
        raise ValueError("stanza must look like disposition:<n> or a status number")
    body = {k: row[k] for k in ("label", "description", "disabled") if row.get(k) not in (None, "")}
    try:
        service.get(BASE + "/" + quote(stanza, safe=""))
        exists = True
    except Exception:  # 404 means the stanza does not exist yet
        exists = False
    if exists:
        return [("POST", BASE + "/" + quote(stanza, safe=""), body, "update " + stanza)]
    body["name"] = stanza
    return [("POST", BASE, body, "create " + stanza)]


OPS = {"upsert": upsert}


if __name__ == "__main__":
    from restops import make_command, dispatch
    import sys
    dispatch(make_command(OPS), sys.argv, sys.stdin, sys.stdout, __name__)
