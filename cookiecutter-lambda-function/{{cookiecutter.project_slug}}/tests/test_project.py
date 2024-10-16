from {{project_slug}} import app{% if endpoint == "y" %}


def test_endpoint():
    assert app.index() == {'hello': 'world'}{% endif %}{% if schedule == "y" %}


def test_schedule():
    assert app.every_hour({'what': 'hello'}) is None{% endif %}
