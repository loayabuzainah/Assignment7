# ─────────────────────────────────────────────────────────────────────────────
# INFS3203 · Lab 7 — Dockerfile
# Complete each instruction below. Use Docker Hub to find the right base image.
# ─────────────────────────────────────────────────────────────────────────────

# Step 1: Choose a base image
# Hint: search https://hub.docker.com for an official Python image.
# Use a specific version tag (e.g. python:3.11-slim) — avoid 'latest'.
FROM _______________

# Step 2: Set the working directory inside the container
WORKDIR _______________

# Step 3: Copy the requirements file into the container
# Why copy this BEFORE the rest of the code?
COPY _______________

# Step 4: Install Python dependencies
# Hint: use pip install with the -r flag and add --no-cache-dir to keep the image small
RUN _______________

# Step 5: Copy the rest of the application source code
COPY _______________

# Step 6: Expose the port the app listens on
# Hint: check app.py to find the port number
EXPOSE _______________

# Step 7: Set the command to start the application
# Hint: the entry point is app.py
CMD _______________
