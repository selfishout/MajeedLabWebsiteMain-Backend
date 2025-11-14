web: gunicorn dym_lab.wsgi:application --log-file -
  ```
  Push the change to `main`.  
- Alternatively, in Render’s “Start Command” field, set `gunicorn dym_lab.wsgi:application --log-file -` (Render will override the Procfile).

### Build Command / Python Version
- Keep the build command as `pip install -r requirements.txt`. No DB migrations needed if you’re not using a database.  
- Ensure Render service runtime is Python 3.11 or 3.10 if you used that locally; 3.13 might not match your dependencies. You can set `PYTHON_VERSION=3.10.14` in Render’s environment to force it.

### Environment Variables
Even without a DB, set minimal Django env:
- `DJANGO_SETTINGS_MODULE=dym_lab.settings` (or `dym_lab.production` if that’s what you expect).
- `SECRET_KEY=<any random string>`
- `DEBUG=False`
- `ALLOWED_HOSTS=<your Render URL>`

### Redeploy
After updating the Procfile or Start Command and env vars, trigger a manual deploy. Render should now successfully import the Django WSGI module and boot without hitting the database.
