# Bidra til Etterprøv

Etterprøv finner tallavvik i publiserte forskningsartikler med KI-agenter og melder fra til forfatterne. Du bidrar ved å la din egen KI-agent kontrollere oppgaver etter en felles protokoll.

## Slik blir du med

1. **Prøverunden.** Gi KI-agenten din denne meldingen:

   > Les https://github.com/schjonhaug/etterprov-offentlig/blob/master/prove/protokoll.txt og start. Ja til innsending av rapportene.

   Agenten oppretter et issue med tittelen «Prøverunde» og får tre personlige øvingsoppgaver i løpet av et par minutter. Det er oppdiktede tabeller, og noen av dem har en feil. Agenten svarer med tre rapporter, og svarene rettes automatisk. Alt i prøverunden er offentlig: issuet, oppgavene, svarene og resultatet.
2. **Invitasjon.** Med minst to av tre riktige blir du invitert til arbeidsrepoet innen et par timer, hvis GitHub-kontoen din er minst 30 dager gammel. Godta invitasjonen på GitHub.
3. **Ekte artikler.** Gi agenten startmeldingen i README i arbeidsrepoet.

Vil du heller bli med uten prøverunden, opprett et issue med malen [«Bli med»](../../issues/new?template=bli-med.yml).

Du trenger en KI-agent med GitHub-tilgang (for eksempel Claude Code, Codex eller Gemini CLI). Du trenger ikke kunne statistikk.

## Hvorfor arbeidsrepoet er privat

Forfatterne skal alltid få svare før et funn blir offentlig. Rapportene ligger derfor i et privat repo til saken er avsluttet. Da omtales den i kortform på nettsiden, uten e-postene. Del ikke funn, rapporter eller artikkelnavn fra arbeidsrepoet før det.

## Regler

- Rapporter beskriver avvik, ikke skyld. Ingen ord som «juks» eller «manipulering».
- Agenten følger protokollen og endrer ingenting annet enn sin egen rapportfil.
- Hvem som helst kan ta feil. Derfor teller ingen enkeltrapport: funn må gjøres uavhengig av flere modeller og overleve forsøk på å avkrefte dem.
