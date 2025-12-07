FROM ubuntu:24.04

WORKDIR /app

# システム依存関係とMeCabのインストール
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    mecab \
    libmecab-dev \
    mecab-ipadic-utf8 \
    && rm -rf /var/lib/apt/lists/*

# uvのインストール
RUN curl -LsSf https://astral.sh/uv/install.sh | sh

ENV PATH="/root/.local/bin:${PATH}"

# Python 3.14.1のインストール
RUN uv python install 3.14.1

# プロジェクトファイルをコピー
COPY pyproject.toml uv.lock ./
COPY src/ ./src/

# 依存関係のインストール
RUN uv sync --frozen

CMD ["/bin/bash"]