## tuckersylvia.com

This site uses Pelican and the `bootstrap2-dark` theme in `themes/bootstrap2-dark/`. The theme is vendored from [getpelican/pelican-themes](https://github.com/getpelican/pelican-themes/tree/2b80541d755cd2d7891672650a52444e4d685e22/bootstrap2-dark) with local fixes for feeds, tags, icons, and archive links. GitHub Actions builds from the same files; no separate theme install is required.

### Local preview

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/pelican content -s pelicanconf.py -lr -b 127.0.0.1
```

Use `publishconf.py` instead of `pelicanconf.py` for the production build. `content/assets` points to the canonical `assets/` directory so Pelican preserves existing public asset URLs.

### About the site
This is the repository for my personal website, tuckersylvia.com, hosted freely on GitHub Pages. Here I will attempt to publish occasional posts of projects I work on, tidbits and obscure how tos I find, and general things that interest me and warrant sharing. I hope to get used tot he blg like a hacker workflow using the Jekyll integration, but might revert back to my python roots and use the Nikola SSG for publishing, but time will tell. i Hope to create a reasonable home/landing page, an about/contact page, a cv/pubications/research interests page, a code projects page, a car repair page, and some more generaly blog posty kind of stuff. Feel free to browse the repo, it contains all the assets and content used to build the site. 
