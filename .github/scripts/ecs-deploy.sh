#!/usr/bin/env bash
# Deploy one image (by digest) to an environment: run migrations, roll the API service, smoke test.
# Usage: ecs-deploy.sh <staging|production> <registry/repo@sha256:...>
set -euo pipefail

ENV_NAME="$1"
IMAGE="$2"
case "$IMAGE" in *@sha256:*) ;; *) echo "image must be pinned by digest" >&2; exit 1 ;; esac

param() { aws ssm get-parameter --name "/hcm/${ENV_NAME}/deploy/$1" --query Parameter.Value --output text; }
CLUSTER=$(param cluster)
SERVICE=$(param api_service)
SUBNETS=$(param subnets)
SG=$(param security_group)
BASE_URL=$(param base_url)
MIGRATE_FAMILY=$(param migrate_family)

# Copy a task definition with a new image for every container; print the new ARN.
register_with_image() {
  aws ecs describe-task-definition --task-definition "$1" --query taskDefinition --output json \
    | jq --arg img "$IMAGE" '.containerDefinitions |= map(.image = $img)
        | del(.taskDefinitionArn, .revision, .status, .requiresAttributes, .compatibilities,
              .registeredAt, .registeredBy, .deregisteredAt)' > /tmp/taskdef.json
  aws ecs register-task-definition --cli-input-json file:///tmp/taskdef.json \
    --query taskDefinition.taskDefinitionArn --output text
}

echo "::group::Migrations"
MIGRATE_TD=$(register_with_image "$MIGRATE_FAMILY")
if [ -f backend/alembic.ini ]; then OVERRIDE='{"containerOverrides":[{"name":"migrate","command":["alembic","upgrade","head"]}]}'
else OVERRIDE='{"containerOverrides":[]}'; fi
TASK=$(aws ecs run-task --cluster "$CLUSTER" --launch-type FARGATE --task-definition "$MIGRATE_TD" \
  --network-configuration "awsvpcConfiguration={subnets=[${SUBNETS}],securityGroups=[${SG}],assignPublicIp=DISABLED}" \
  --overrides "$OVERRIDE" --query 'tasks[0].taskArn' --output text)
aws ecs wait tasks-stopped --cluster "$CLUSTER" --tasks "$TASK"
CODE=$(aws ecs describe-tasks --cluster "$CLUSTER" --tasks "$TASK" --query 'tasks[0].containers[0].exitCode' --output text)
[ "$CODE" = "0" ] || { echo "migration task failed with exit code $CODE" >&2; exit 1; }
echo "::endgroup::"

echo "::group::Roll API service"
CURRENT_TD=$(aws ecs describe-services --cluster "$CLUSTER" --services "$SERVICE" --query 'services[0].taskDefinition' --output text)
NEW_TD=$(register_with_image "$CURRENT_TD")
aws ecs update-service --cluster "$CLUSTER" --service "$SERVICE" --task-definition "$NEW_TD" --query service.serviceArn --output text
aws ecs wait services-stable --cluster "$CLUSTER" --services "$SERVICE"
ROLLOUT=$(aws ecs describe-services --cluster "$CLUSTER" --services "$SERVICE" --query 'services[0].deployments[0].rolloutState' --output text)
RUNNING_TD=$(aws ecs describe-services --cluster "$CLUSTER" --services "$SERVICE" --query 'services[0].taskDefinition' --output text)
[ "$RUNNING_TD" = "$NEW_TD" ] && [ "$ROLLOUT" = "COMPLETED" ] || { echo "deployment rolled back by circuit breaker" >&2; exit 1; }
echo "::endgroup::"

echo "::group::Smoke test"
for i in $(seq 1 20); do
  if curl -fsS "${BASE_URL}/health/ready" | tee /tmp/ready.json | grep -q '"status":"ok"'; then
    echo; echo "${ENV_NAME} healthy on ${IMAGE}"
    echo "Deployed \`${IMAGE}\` to **${ENV_NAME}**" >> "$GITHUB_STEP_SUMMARY"
    exit 0
  fi
  sleep 6
done
echo "smoke test failed" >&2; exit 1
