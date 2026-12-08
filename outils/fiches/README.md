# Générateur des fiches mémo (PDF)

Un script par fiche : `render_<chapitre>_<séance>.py`. Il écrit le PDF dans `fiches/`.

    pip install playwright && playwright install chromium
    cd outils/fiches && python3 render_email_2.py

Pensez ensuite à changer le `?v=` du lien de la fiche dans `index.html`.
