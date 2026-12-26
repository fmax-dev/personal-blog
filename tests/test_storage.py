from datetime import date


def test_create_then_get_round_trips(store, make_form):
    created = store.create(make_form(title="Café ☕", content="line\n\n---\n\nmore"))
    assert created.post_id == 1
    assert store.get(1) == created
    assert (store.directory / "1.md").exists()


def test_get_missing_returns_none(store):
    assert store.get(99) is None

def test_list_is_newest_first_and_hides_drafts(store, make_form): 
    store.create(make_form(title="old", published_on=date(2025, 1, 1)))
    store.create(make_form(title="new", published_on=date(2026, 1, 1)))
    store.create(make_form(title="wip", status="draft"))
    assert [p.title for p in store.list_posts()] == ["new", "old"]
    assert len(store.list_posts(include_drafts=True)) == 3