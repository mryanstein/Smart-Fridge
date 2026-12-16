from fridge_manager import __main__ as app_entry


def test_run_starts_flet_with_app_main(monkeypatch) -> None:
    started_apps: list[object] = []
    monkeypatch.setattr(app_entry.ft, "run", started_apps.append)

    app_entry.run()

    assert started_apps == [app_entry.app_main]
