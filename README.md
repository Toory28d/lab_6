# Laboratory Work 6 — A Serverless Function and CI/CD

Student: Essaulov Denis. Variant B-2 (local runner, no AWS).

## 1. Run in Windows PowerShell

From the extracted project directory:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -v
.\.venv\Scripts\python.exe local_runner.py
```

In a second terminal:

```powershell
curl.exe -i http://127.0.0.1:8000/time
curl.exe -i -H "Content-Type: application/json" --data-binary '{\"message\":\"hello\"}' http://127.0.0.1:8000/echo
curl.exe -i -H "Content-Type: application/json" --data-binary '{}' http://127.0.0.1:8000/echo
curl.exe -i http://127.0.0.1:8000/unknown
```

If your PowerShell version handles JSON argument quoting differently, use:

```powershell
Invoke-RestMethod -Uri http://127.0.0.1:8000/echo -Method POST -ContentType 'application/json' -Body '{"message":"hello"}'
```

Expected HTTP statuses: 200, 200, 400, 404. Stop the server with Ctrl+C.

## 2. GitHub Actions: green → red → green

Create an empty repository on GitHub, e.g. `distributed-cloud-lab6`, with no README or gitignore. Copy its HTTPS URL. Execute:

```powershell
git init
git add .
git commit -m "feat: serverless function with tests and CI"
git branch -M main
git remote add origin https://github.com/YOUR_LOGIN/distributed-cloud-lab6.git
git push -u origin main
```

In GitHub → Actions → ci-cd, open the run and confirm both `test` and `package` are green. Capture `screenshots/03_actions_green.png`. In the run summary, capture `lambda-package` under Artifacts as `screenshots/06_artifact.png`.

After the first run finishes, temporarily edit only the expected value in `test_echo_returns_message`:

```powershell
$p = 'tests/test_handler.py'
(Get-Content $p -Raw).Replace('{"reply": "hello"}', '{"reply": "wrong"}') | Set-Content -Encoding utf8 $p
git add $p
git commit -m "test: demonstrate CI failure"
git push
```

Open the second run after it finishes. Confirm `test` fails and `package` is skipped. Capture `screenshots/04_actions_red.png`.

Restore the exact original file and push:

```powershell
git restore --source=HEAD~1 -- tests/test_handler.py
git add tests/test_handler.py
git commit -m "fix: restore correct echo assertion"
git push
```

Confirm both jobs succeed again. Capture `screenshots/05_actions_fixed.png`. Ensure the artifact `lambda-package` is visible in the final run. Add the actual repository URL to `repository_link.txt` (replace the placeholder), add the screenshots, and commit/push the final evidence if desired. Re-create the submission ZIP with the name `Essaulov_Denis_Lab6.zip` including the hidden `.github` directory but excluding `.git`, `.venv`, caches and secrets.

## 3. Evidence and limitations

- `logs/`: actual local test and HTTP output. The local environment had Python 3.13.5; the GitHub workflow specifies the required Python 3.12. Run the same tests on 3.12 before submitting.
- `screenshots/01_tests.png` and `02_http_calls.png`: captures of the actual local execution logs displayed in a terminal. The red/fixed logs are local demonstrations, not GitHub Actions evidence.
- `lambda_function.zip`: local packaging output; the remote `lambda-package` artifact must be obtained from a successful GitHub Actions run.
- `report.pdf`: answers to the four reflection questions and local results.
- `spec.md`: reconstructed contract based on the Lab 6 brief, since the original Lab 2 specification was not available.
- The GitHub repository, its real red/green runs, and screenshots are not yet created or verified. Do not submit until the repository link and required Actions evidence are added.
