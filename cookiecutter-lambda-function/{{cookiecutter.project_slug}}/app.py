from chalice import Chalice

app = Chalice(app_name='{{ project_slug }}')
{%- if endpoint == "y" %}


@app.route('/')
def index():
    return {'hello': 'world'}
{%- endif %}
{%- if schedule == "y" %}


@app.schedule('rate(1 hour)')
def every_hour(event):
    print(event.to_dict())
{%- endif %}
