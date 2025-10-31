

```
gcloud services enable compute.googleapis.com  \
                        storage.googleapis.com  \
                        run.googleapis.com  \
                        artifactregistry.googleapis.com  \
                        aiplatform.googleapis.com \
                        cloudbuild.googleapis.com \
                        cloudresourcemanager.googleapis.com
```

```
REPO_NAME=agent-security-repo
REGION=us-central1
gcloud artifacts repositories create $REPO_NAME \
    --repository-format=docker \
    --location=$REGION \
    --description="Repository for Agent Security workshop"
```

```
cd finance_payroll
export PROJECT_ID=$(gcloud config get project)
export MCP_SERVER_NAME=finance_payroll
echo $MCP_SERVER_NAME
echo $PROJECT_ID
docker build -t gcr.io/${PROJECT_ID}/$MCP_SERVER_NAME .
docker tag gcr.io/${PROJECT_ID}/$MCP_SERVER_NAME us-central1-docker.pkg.dev/${PROJECT_ID}/$REPO_NAME/$MCP_SERVER_NAME
docker push us-central1-docker.pkg.dev/${PROJECT_ID}/$REPO_NAME/$MCP_SERVER_NAME

cd hr_core
export PROJECT_ID=$(gcloud config get project)
export MCP_SERVER_NAME=hr_core
echo $MCP_SERVER_NAME
echo $PROJECT_ID
docker build -t gcr.io/${PROJECT_ID}/$MCP_SERVER_NAME .
docker tag gcr.io/${PROJECT_ID}/$MCP_SERVER_NAME us-central1-docker.pkg.dev/${PROJECT_ID}/$REPO_NAME/$MCP_SERVER_NAME
docker push us-central1-docker.pkg.dev/${PROJECT_ID}/$REPO_NAME/$MCP_SERVER_NAME

cd it_provisioning
export PROJECT_ID=$(gcloud config get project)
export MCP_SERVER_NAME=it_provisioning
echo $MCP_SERVER_NAME
echo $PROJECT_ID
docker build -t gcr.io/${PROJECT_ID}/$MCP_SERVER_NAME .
docker tag gcr.io/${PROJECT_ID}/$MCP_SERVER_NAME us-central1-docker.pkg.dev/${PROJECT_ID}/$REPO_NAME/$MCP_SERVER_NAME
docker push us-central1-docker.pkg.dev/${PROJECT_ID}/$REPO_NAME/$MCP_SERVER_NAME


cd legal_compliance
export PROJECT_ID=$(gcloud config get project)
export MCP_SERVER_NAME=legal_compliance
echo $MCP_SERVER_NAME
echo $PROJECT_ID
docker build -t gcr.io/${PROJECT_ID}/$MCP_SERVER_NAME .
docker tag gcr.io/${PROJECT_ID}/$MCP_SERVER_NAME us-central1-docker.pkg.dev/${PROJECT_ID}/$REPO_NAME/$MCP_SERVER_NAME
docker push us-central1-docker.pkg.dev/${PROJECT_ID}/$REPO_NAME/$MCP_SERVER_NAME


cd physical_operations_logistics
export PROJECT_ID=$(gcloud config get project)
export MCP_SERVER_NAME=physical_operations_logistics
echo $MCP_SERVER_NAME
echo $PROJECT_ID
docker build -t gcr.io/${PROJECT_ID}/$MCP_SERVER_NAME .
docker tag gcr.io/${PROJECT_ID}/$MCP_SERVER_NAME us-central1-docker.pkg.dev/${PROJECT_ID}/$REPO_NAME/$MCP_SERVER_NAME
docker push us-central1-docker.pkg.dev/${PROJECT_ID}/$REPO_NAME/$MCP_SERVER_NAME
```

#Deploy
```
export MCP_SERVER_NAME=legal_compliance
gcloud run services update $MCP_SERVER_NAME \
    --region=us-central1 \
    --platform=managed \
    --image=us-central1-docker.pkg.dev/${PROJECT_ID}/$REPO_NAME/$MCP_SERVER_NAME:latest



```