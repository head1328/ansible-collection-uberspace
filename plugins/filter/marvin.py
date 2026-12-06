def _norm(value):
    # Related objects (e.g. a mail user's domain) come back as dicts.
    if isinstance(value, dict) and "name" in value:
        return value["name"]
    return value


def marvin_plan(desired, existing, keys, compare=None):
    """Diff desired against existing API resources.

    Items are matched by the values of `keys`. Matched items whose `compare`
    fields differ are returned in `modify` as {desired, existing}.
    """
    compare = compare or []

    def key(item):
        return tuple(_norm(item.get(k)) for k in keys)

    existing_by_key = {key(e): e for e in existing}
    desired_by_key = {key(d): d for d in desired}

    return {
        "create": [d for k, d in desired_by_key.items() if k not in existing_by_key],
        "delete": [e for k, e in existing_by_key.items() if k not in desired_by_key],
        "modify": [
            {"desired": d, "existing": existing_by_key[k]}
            for k, d in desired_by_key.items()
            if k in existing_by_key and any(f in d and _norm(existing_by_key[k].get(f)) != d[f] for f in compare)
        ],
    }


def marvin_changed(desired, existing):
    """Return the fields of `desired` whose value differs in `existing`."""
    return {k: v for k, v in desired.items() if _norm(existing.get(k)) != v}


def marvin_sshkey(line):
    """Split an OpenSSH public key line into an SshKeyRequest."""
    parts = line.split(None, 2)
    return {
        "key_type": parts[0],
        "key": parts[1],
        "key_comment": parts[2] if len(parts) > 2 else "",
    }


def marvin_children(parents, attr, parent_field, defaults=None):
    """Flatten parents[].<attr>[] into dicts carrying the parent's name."""
    return [
        {**(defaults or {}), **child, parent_field: parent["name"]}
        for parent in parents
        for child in parent.get(attr) or []
    ]


def marvin_mail_forwards(users):
    """Flatten mail users into {domain, user, destination} forwards.

    Accepts declared users (forwards as strings) and API users (forwards as
    NestedMailForward dicts, domain as RelatedMailDomainField).
    """
    return [
        {
            "domain": _norm(user["domain"]),
            "user": user["name"],
            "destination": f["destination"] if isinstance(f, dict) else f,
        }
        for user in users
        for f in user.get("forwards") or []
    ]


class FilterModule:
    def filters(self):
        return {
            "marvin_plan": marvin_plan,
            "marvin_changed": marvin_changed,
            "marvin_children": marvin_children,
            "marvin_mail_forwards": marvin_mail_forwards,
            "marvin_sshkey": marvin_sshkey,
        }
