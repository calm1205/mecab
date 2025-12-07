# MeCab

## ホストマシン セットアップ

```bash
brew install mecab mecab-ipadic
uv venv
source .venv/bin/activate
uv sync
uv run python -m src.main
```

## Docker セットアップ

```bash
docker-compose build
docker-compose run --rm mecab uv run python -m src.main
```
