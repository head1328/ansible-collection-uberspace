from ansible_collections.head1328.uberspace.plugins.filter.marvin import (
    marvin_changed,
    marvin_children,
    marvin_mail_forwards,
    marvin_plan,
    marvin_sshkey,
)


def test_plan_splits_into_create_delete_modify():
    desired = [{"name": "a", "value": 1}, {"name": "b", "value": 2}]
    existing = [{"pk": 1, "name": "b", "value": 3}, {"pk": 2, "name": "c", "value": 0}]

    plan = marvin_plan(desired, existing, ["name"], ["value"])

    assert plan["create"] == [{"name": "a", "value": 1}]
    assert plan["delete"] == [{"pk": 2, "name": "c", "value": 0}]
    assert plan["modify"] == [{"desired": desired[1], "existing": existing[0]}]


def test_plan_leaves_equal_items_alone():
    plan = marvin_plan([{"name": "a", "value": 1}], [{"pk": 1, "name": "a", "value": 1}], ["name"], ["value"])

    assert plan == {"create": [], "delete": [], "modify": []}


def test_plan_ignores_compare_fields_not_declared():
    plan = marvin_plan([{"name": "a"}], [{"pk": 1, "name": "a", "value": 1}], ["name"], ["value"])

    assert plan["modify"] == []


def test_plan_without_compare_never_modifies():
    plan = marvin_plan([{"name": "a", "value": 1}], [{"name": "a", "value": 2}], ["name"])

    assert plan == {"create": [], "delete": [], "modify": []}


def test_plan_matches_related_objects_by_name():
    desired = [{"domain": "example.com", "name": "info", "comment": "new"}]
    existing = [{"pk": 1, "domain": {"name": "example.com"}, "name": "info", "comment": "old"}]

    plan = marvin_plan(desired, existing, ["domain", "name"], ["comment"])

    assert plan["create"] == []
    assert plan["delete"] == []
    assert plan["modify"] == [{"desired": desired[0], "existing": existing[0]}]


def test_plan_distinguishes_composite_keys():
    desired = [{"domain": "example.com", "path": "/"}]
    existing = [{"domain": "example.org", "path": "/"}]

    plan = marvin_plan(desired, existing, ["domain", "path"])

    assert plan["create"] == desired
    assert plan["delete"] == existing


def test_changed_returns_only_differing_fields():
    desired = {"a": 1, "b": 2, "domain": "example.com"}
    existing = {"a": 1, "b": 3, "domain": {"name": "example.com"}}

    assert marvin_changed(desired, existing) == {"b": 2}


def test_changed_reports_fields_missing_in_existing():
    assert marvin_changed({"a": 1}, {}) == {"a": 1}


def test_sshkey_keeps_comment_with_spaces():
    assert marvin_sshkey("ssh-ed25519 AAAA user@client-01 laptop") == {
        "key_type": "ssh-ed25519",
        "key": "AAAA",
        "key_comment": "user@client-01 laptop",
    }


def test_sshkey_without_comment():
    assert marvin_sshkey("ssh-ed25519 AAAA") == {"key_type": "ssh-ed25519", "key": "AAAA", "key_comment": ""}


def test_children_apply_defaults_and_parent_name():
    parents = [
        {"name": "example.com", "backends": [{"path": "/", "port": 8080}, {"path": "/api"}]},
        {"name": "example.org", "backends": None},
        {"name": "example.net"},
    ]

    children = marvin_children(parents, "backends", "domain", {"port": None, "remove_prefix": False})

    assert children == [
        {"path": "/", "port": 8080, "remove_prefix": False, "domain": "example.com"},
        {"path": "/api", "port": None, "remove_prefix": False, "domain": "example.com"},
    ]


def test_children_parent_name_overrides_child_field():
    children = marvin_children([{"name": "example.com", "headers": [{"domain": "other"}]}], "headers", "domain")

    assert children == [{"domain": "example.com"}]


def test_mail_forwards_declared_and_api_shapes_match():
    declared = [{"name": "info", "domain": "example.com", "forwards": ["info@example.org"]}]
    api = [
        {
            "name": "info",
            "domain": {"name": "example.com"},
            "forwards": [{"pk": 1, "destination": "info@example.org"}],
        }
    ]

    expected = [{"domain": "example.com", "user": "info", "destination": "info@example.org"}]
    assert marvin_mail_forwards(declared) == expected
    assert marvin_mail_forwards(api) == expected


def test_mail_forwards_skip_users_without_forwards():
    users = [{"name": "info", "domain": "example.com"}, {"name": "admin", "domain": "example.com", "forwards": None}]

    assert marvin_mail_forwards(users) == []
