# 🚀 New Project Setup Guide

新しいプロジェクトを作成する際に、効率的で自動化されたデプロイフローを構築するガイドです。

## Quick Start

### Step 1: Create Project Directory & Git Repo
```bash
mkdir ~/your-project-name
cd ~/your-project-name
git init
# プロジェクトファイルを作成
git add .
git commit -m "Initial commit"
git branch -M main
```

### Step 2: Create GitHub Private Repository
```bash
export PATH="$HOME/.local/bin:$PATH"
gh repo create your-project-name --private --source=. --remote=origin --push
```

### Step 3: Add CLAUDE.md to Project
プロジェクトルートに `CLAUDE.md` を作成：

```markdown
# Your Project Name - Guidelines

## Deployment Flow

### Development
- Create feature branch
- Make changes & commit
- `git push origin <branch-name>`
- Vercel automatically generates preview

### Production Deployment
- When ready to deploy: "公開してください" と指示
- Claude が本番環境にプロモート
- アプリが世界中に公開

## Repository
- GitHub: https://github.com/vamos3150/your-project-name
```

### Step 4: Push to GitHub & Add to Vercel
1. GitHub にプッシュ
2. Vercel ダッシュボードで GitHub リポジトリをインポート
3. Vercel が自動的にビルド＆デプロイ

## Benefits of This Flow

✅ **Development**: 完全自動化（GitHub push → Vercel auto-deploy）
✅ **Production**: 手動制御（プロンプト指示 → 反映）
✅ **Safety**: 本番デプロイは明示的指示が必須
✅ **Efficiency**: 将来は指示だけで完結

## Example Projects

- **simple-alarm-app**: https://github.com/vamos3150/simple-alarm-app
  - Public URL: https://simple-alarm-app-smoky.vercel.app
  - Vercel: https://vercel.com/satouryouta244-2796/simple-alarm-app

## Next Session Reminder

次のセッションで新しいプロジェクトを開始する場合、このガイドに従ってください。
Claude のメモリに手順が記録されているので、参考にしてください。
