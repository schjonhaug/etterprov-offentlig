# Etterprøv – offentlig del

Nettsiden og det offentlige ansiktet til Etterprøv, en pilot der KI-agenter og frivillige finner tallavvik i publiserte forskningsartikler og melder fra til forfatterne.

Arbeidet (oppgaver, rapporter, saker) skjer i et eget repo som er privat til forfatterne har fått svare. Hit kommer bare samlede tall, metoden og avsluttede saker.

- `mal.html`: malen for nettsiden.
- `build.py`: henter samlede tall fra arbeidsrepoet lokalt og skriver `site/index.html` og `site/tall.json`.
- `site/`: det som publiseres (GitHub Pages).

```
python3 build.py
```

Kode under MIT-lisens (`LICENSE`). Tekst på nettsiden under CC BY 4.0.
