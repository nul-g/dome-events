# GitHub Pages ＋ GitHub Actions 公開手順

## 1. GitHub でリポジトリを作成
1. GitHub（https://github.com/）にログインし、右上の **「+」→「New repository」** をクリックします。
2. Repository name（例：`dome-events`）を入力し、**Public** を選んで **Create repository** を押します。

## 2. ファイルをアップロード（ブラウザだけでOK）
1. 作成したリポジトリ画面の **「uploading an existing file」** をクリックします。
2. このZIPを解凍した中身の **すべて**（`index.html`, `events.json`, `scripts/`, `.github/`）をドラッグ＆ドロップします。
   ※ `.github` フォルダは隠しフォルダ扱いになる場合があるため、Macでは `Cmd + Shift + .`、Windowsでは「隠しファイル」を表示して一緒にドラッグしてください。
3. 下の **「Commit changes」** を押します。

## 3. GitHub Pages で公開URLを発行
1. リポジトリの **Settings → Pages** を開きます。
2. **Build and deployment > Source** で **Deploy from a branch** を選び、Branch を **main / (root)** にして **Save** を押します。
3. 1〜2分後に画面上部に `https://<ユーザー名>.github.io/<リポジトリ名>/` の公開URLが表示されます。

## 4. 毎日自動更新（GitHub Actions）を確認
1. リポジトリの **Actions** タブを開き、**Daily Event Schedule Update** を選択して **Run workflow** で初回テストができます。
2. 以後は毎日朝6時（日本時間）に自動実行され、`events.json` が最新化されます。
