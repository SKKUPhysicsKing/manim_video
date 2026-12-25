FROM mcr.microsoft.com/devcontainers/python:1-3.12-bookworm

# Native extensions for Cairo and ManimPango, Korean glyphs and media inspection.
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    build-essential pkg-config libcairo2-dev libpango1.0-dev \
    fontconfig fonts-noto-cjk ffmpeg poppler-utils \
    texlive-latex-extra texlive-fonts-recommended texlive-science dvisvgm \
    && rm -rf /var/lib/apt/lists/*
