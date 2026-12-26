# KFUEIT Readers and Writers Club website

Django, plain HTML, CSS and JavaScript. No database and no build step.

## Run it locally

Needs Python 3.12 or newer.

```bash
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # DEBUG=True is already set in it
python manage.py runserver
```

`python manage.py test` checks every page and catches most slips in the data files.

## Change the content

| To change | Edit | Images go in `static/images/` |
|---|---|---|
| Social links, menu, home text, calendar dates, footer writers | `club/data.py` | `home/`, `writers/` |
| Team | `team/data.py` | `team/` |
| Publications | `publications/data.py`, and the text in `publications/templates/publications/posts/<slug>.html` | |
| Events | `events/data.py`, and the text in `events/templates/events/details/<slug>.html` | `events/` |
| TableTalk books | `tabletalk/data.py` | `books/` |

Each entry already names the image it expects. Until that file exists a
placeholder is shown, so adding a photo or cover is only a matter of dropping in
a file with that name:

- Calendar photo: `home/tabletalk.jpg`
- Writers: `writers/<name>.png`, transparent, about 240 x 290, cut off flat at
  the chest with the shoulders touching both sides
- Team: `team/<name>.jpg`, portrait, about 4:5
- Book covers: `books/<name>.jpg`, about 2:3

Events show on the home calendar by themselves. Colours and fonts are all in
`static/css/tokens.css`.

## Deploy on Vercel

Vercel finds the project through `manage.py`, runs `collectstatic` and serves
the static files itself, so `vercel.json` is not needed. Add these under
Project Settings > Environment Variables:

| Name | Value |
|---|---|
| `SECRET_KEY` | a long random string |
| `EMAIL_HOST` | for Gmail, `smtp.gmail.com` |
| `EMAIL_PORT` | `465` or `587` |
| `EMAIL_HOST_USER` | the account that sends the letters |
| `EMAIL_HOST_PASSWORD` | for Gmail, an App Password |
| `CLUB_EMAIL` | the inbox that receives them |
| `EXTRA_ALLOWED_HOSTS` | only for a custom domain |

Leave `DEBUG` out. If `DJANGO_SETTINGS_MODULE` was set there before, change it
to `config.settings`.

Fonts (IM Fell Double Pica, Alegreya, Noto Nastaliq Urdu) are under the SIL Open
Font License.
