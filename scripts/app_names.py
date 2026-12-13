"""Localized launcher names: writes res/values-xx/strings.xml (English is the default from capacitor.config.json)."""
import pathlib
NAMES={'en': 'Clearer Days – Alcohol', 'hu': 'Tisztább napok – Alkohol', 'nl': 'Heldere Dagen – Alcohol', 'de': 'Klarere Tage – Alkohol', 'es': 'Días más claros – Alcohol', 'fr': 'Des jours plus clairs – Alcool', 'pl': 'Jaśniejsze dni – Alkohol'}
res=pathlib.Path(__file__).resolve().parent.parent/'android'/'app'/'src'/'main'/'res'
for lg,name in NAMES.items():
    if lg=='en': continue
    d=res/('values-'+lg);d.mkdir(parents=True,exist_ok=True)
    (d/'strings.xml').write_text('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <string name="app_name">%s</string>\n    <string name="title_activity_main">%s</string>\n</resources>\n'%(name,name),encoding='utf-8')
print('app names:',sorted(NAMES))
