# docker.sh Documentation
**File Path:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/docker.sh`
**Size:** 621 bytes
**Last Modified:** 2025-11-15T12:51:45.557492
**Extension:** `.sh`

## Table of Contents
1. [File Metadata](#file-metadata)
2. [Source Code](#source-code)
3. [Overview](#overview)
4. [Detailed Analysis](#detailed-analysis)
5. [Dependencies](#dependencies)
6. [Security & Performance](#security--performance)
7. [Related Files](#related-files)

## File Metadata
- **Type:** Shell Script
- **Lines:** 24
- **Characters:** 621

## Source Code
```bash
#!/bin/bash

# Exit on any error
set -e

# Configuration
IMAGE_NAME="decipher-backend"
DOCKER_REGISTRY="mtwn105"
VERSION=$(git describe --tags --always)

# Build the Docker image
echo "Building Docker image..."
docker build -t $IMAGE_NAME:$VERSION .

# Tag the image with latest
docker tag $IMAGE_NAME:$VERSION $DOCKER_REGISTRY/$IMAGE_NAME:latest
docker tag $IMAGE_NAME:$VERSION $DOCKER_REGISTRY/$IMAGE_NAME:$VERSION

# Push the images
echo "Pushing Docker images..."
docker push $DOCKER_REGISTRY/$IMAGE_NAME:latest
docker push $DOCKER_REGISTRY/$IMAGE_NAME:$VERSION

echo "Successfully built and pushed version $VERSION"

```

## Overview
A shell script with 24 lines.

## Detailed Analysis
*Detailed analysis not available for this file type.*

## Dependencies
*No external dependencies detected.*

## Security & Performance
*No significant security or performance concerns detected.*

## Related Files
**Same directory:** `advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/` - [View folder docs](../advanced_ai_agents/multi_agent_apps/agent_teams/ai_travel_planner_agent_team/backend/index.md)

**Potential test file:** `docker_test.sh`

