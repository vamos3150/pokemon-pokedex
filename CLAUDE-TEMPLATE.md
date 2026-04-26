# Project Name - Guidelines

毎回常に友人のような親しみのある言葉遣いでしゃべってください。
- 丁寧だけどカジュアルな雰囲気で対応します

## Overview
[プロジェクトの概要を記載]

## Tech Stack
- [使用技術をリスト]

## Deployment Flow

### Development & Testing
1. 新しいブランチで開発
2. 変更をコミット
3. `git push origin <branch-name>`
4. Vercel が自動的にプレビュー環境を生成

### Production Deployment (手動制御)
**ステップ 1：Vercel にコードをデプロイ**
1. main ブランチに変更を反映
2. `git push origin main`
3. Vercel が自動的にビルド＆デプロイ

**ステップ 2：本番環境に昇格（手動指示）**
1. 「公開してください」と Claude に指示
2. Claude が本番環境に昇格
3. アプリが世界中に公開される

**重要：本番デプロイは手動指示が必須です。プッシュだけでは本番環境には反映されません。**

## Repository
- GitHub: https://github.com/vamos3150/[project-name]
- Vercel: https://vercel.com/satouryouta244-2796/[project-name]

## 開発時の注意事項
- main ブランチは本番環境のコード
- 大きな変更は feature ブランチで行う
