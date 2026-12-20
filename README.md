# pdfcalendar
A simple tool to create beautiful photo calendars as PDF files for self-printing.

You can see it in action at [k51.de](https://k51.de).

## Deploy with docker compose
Create a docker-compose.yml 

```
services:
  calendaronline-nginx:
    image: ghcr.io/dpmpc/calendaronline-nginx:latest
    restart: always
    ports:
      - "8000:80"
    depends_on: 
      - calendaronline

  calendaronline:
    image: ghcr.io/dpmpc/calendaronline:latest
    restart: always
    environment:
      - CSRF_TRUSTED_ORIGINS=https://localhost:8000
```

## Used libraries
- [Python 3](https://www.python.org/)
- [Bootstrap 5.3](https://getbootstrap.com/docs/5.3)
- [Cropper.js 1.6.2](https://fengyuanchen.github.io/cropperjs/)
- [django 6.0](https://docs.djangoproject.com/en/6.0/)
- [gunicorn 27](https://gunicorn.org/)
- [icalevents 0.3](https://github.com/jazzband/icalevents)
- [jQuery 4.1](https://api.jquery.com/category/version/4.0)
- [nginx 1.29](https://nginx.org/)
- [meteorjson 3.13](https://github.com/trailofbits/meteorjson/)
- [Pillow (PIL fork) 12](https://pillow.readthedocs.io/en/stable/installation.html)
- [PyFPDF/fpdf2 2.9](https://pyfpdf.github.io/fpdf2/index.html)


### Used fonts
- [Architects Daughter](https://fonts.google.com/specimen/Architects+Daughter/) - Designed by Kimberly Geswein
- [Font Awesome 6.5](https://fontawesome.com/)
- Monsieur La Doulaise - Copyright 2011 Alejandro Paul
- Noto Sans Display - Copyright 2012 Google Inc.
- [Pacifico](https://github.com/googlefonts/Pacifico) - Copyright 2018 The Pacifico Project Authors
- [Purisa](https://linux.thai.net/projects/fonts-tlwg) - Copyright 2003, 2004 Poonlap Veerathanabutr 
- [Sawasdee](https://linux.thai.net/projects/fonts-tlwg) - Copyright 2007 Pol Udomwittayanukul
- [Tippa](http://www.catfonts.de ) - Copyright (c) 2015, CAT-Fonts, Peter Wiegel


# Development
Start a development environment with the following commands:
```
cd web
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export DEBUG=1
python manage.py runserver
```
