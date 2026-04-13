# Use the Microsoft-maintained Python image
FROM mcr.microsoft.com/devcontainers/python:3.11-bookworm

# [Optional] Install additional OS packages
# RUN apt-get update && export DEBIAN_FRONTEND=noninteractive \
#     && apt-get -y install --no-install-recommends <your-package-list-here>

# Ensure we are using the non-root user 'vscode'
USER vscode

# Set the working directory
#WORKDIR /workspaces/${localWorkspaceFolderBasename}
WORKDIR /workspaces/DynamoDB

# The actual pip install happens via the postCreateCommand in devcontainer.json,
# but having the environment ready here is best practice.
# This keeps the container running in the background
CMD ["sleep", "infinity"]