# Medical Camp Registration Portal
- level1, level2: open index.html in a browser.
- level3 to level5: in that folder run `pip install -r requirements.txt`, then `python app.py`, and open http://127.0.0.1:5000
- Admin (level4, level5): /admin, username admin, password admin123. Set ADMIN_PASSWORD before putting it online.
- Test (level5): `python test_app.py`
- Deploy (level5): start command `gunicorn app:app`. SQLite data may be lost on hosts without a persistent disk.

Camp names, dates, places and contact details are sample data.
