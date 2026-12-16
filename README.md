# FastAPI CI/CD Demo — Azure App Service

A small FastAPI application with GitHub Actions CI/CD to Azure App Service.

## Project structure

```text
fastapi-azure-appservice-cicd/
├── .github/
│   └── workflows/
│       └── deploy.yml
├── tests/
│   └── test_main.py
├── main.py
├── requirements.txt
├── startup.sh
├── .gitignore
└── README.md
```

## 1. Run locally

Python 3.11 is recommended.

```bash
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: `.venv\Scripts\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Install dependencies and start the app:

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Open:
- API: http://127.0.0.1:8000/
- Swagger UI: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

Run tests:

```bash
pytest -v
```

## 2. Create Azure App Service

In the Azure portal:

1. Create a **Web App** resource.
2. Select **Publish: Code** and **Runtime stack: Python 3.11**.
3. Select **Linux** as the operating system.
4. Choose an App Service plan and create the Web App.
5. In the Web App, open **Configuration** (or **Settings > Environment variables**, depending on the portal view).
6. Add this application setting:
   - Name: `SCM_DO_BUILD_DURING_DEPLOYMENT`
   - Value: `true`
7. Save the configuration.
8. Open **Configuration > General settings** and set the startup command to:

   ```bash
   bash startup.sh
   ```

   If your portal presents a Startup Command field under a different section, use that field. The startup command must run `startup.sh` from the deployed project root.

## 3. Configure GitHub repository secrets

In your GitHub repository, go to **Settings > Secrets and variables > Actions > New repository secret**.

Create these two secrets:

| Secret name | Value |
|---|---|
| `AZURE_WEBAPP_NAME` | The Azure Web App resource name (not the full URL) |
| `AZURE_WEBAPP_PUBLISH_PROFILE` | The complete publish profile XML downloaded from Azure |

To download the publish profile:

1. Open your Web App in Azure Portal.
2. Select **Overview**.
3. Select **Get publish profile** and save the downloaded file.
4. Open the XML file in a text editor.
5. Copy the entire XML content into the GitHub secret `AZURE_WEBAPP_PUBLISH_PROFILE`.

Treat the publish profile as a password. Do not commit it to GitHub or put it in source code.

## 4. Push the project to GitHub

Create a repository, then from this project directory run:

```bash
git init
git add .
git commit -m "Initial FastAPI Azure CI/CD project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Replace the remote URL with your repository URL.

## 5. CI/CD workflow

The workflow is `.github/workflows/deploy.yml`.

- On pull requests to `main`: installs dependencies and runs pytest. It does not deploy.
- On pushes to `main`: runs tests first, then deploys to Azure only if tests pass.
- `workflow_dispatch`: allows a manual run from the GitHub Actions tab; the deploy job runs after tests pass.

After pushing, open **GitHub repository > Actions** to monitor the workflow.

## 6. Verify deployment

After a successful deployment, open:

```text
https://YOUR-WEB-APP-NAME.azurewebsites.net/
https://YOUR-WEB-APP-NAME.azurewebsites.net/health
https://YOUR-WEB-APP-NAME.azurewebsites.net/docs
```

Expected root response:

```json
{
  "status": "success",
  "message": "FastAPI is running on Azure App Service!"
}
```

## Troubleshooting

- **Deployment succeeds but the site returns 502/503:** Check the App Service log stream and confirm the startup command is `bash startup.sh`.
- **Dependencies are missing:** Confirm `SCM_DO_BUILD_DURING_DEPLOYMENT=true` is configured and review deployment/build logs.
- **GitHub reports a missing secret:** Check the exact secret names and ensure the publish profile XML was copied in full.
- **Tests fail:** Run `pip install -r requirements.txt` followed by `pytest -v` locally before pushing.

## Security notes

- Never commit publish profiles, passwords, client secrets, or `.env` files.
- Rotate the publish profile if it is exposed.
- For stricter production security, consider replacing publish-profile authentication with Azure OIDC (federated credentials).
