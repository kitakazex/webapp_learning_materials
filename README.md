# Web App Learning Materials

初心者向けの **FastAPI / HTML / CSS / Python** 学習教材です。  
4週間で、かんたんな **メモアプリ / ToDoアプリ** を作りながら、将来的にブログ風ミニCMSにもつながる基礎を身につけることを目指します。

---

## 学習の目標

4週目の終わりに、次の状態を目指します。

- トップページが表示できる
- フォームからデータ送信できる
- 一覧表示できる
- SQLiteに保存できる
- 更新・削除ができる
- GitHubに公開できる

---

## この教材で作るもの

- 簡単なメモアプリ
- または ToDoアプリ
- さらに発展として、ブログ風ミニCMSの入り口まで見えるレベル

---

## 学習の進め方

- 1日 30分〜1時間でOK
- 毎日 少しでも手を動かす
- わからなくても まず画面を表示してみる
- 完璧を目指さず、動けばOKで進める

---

## 週ごとのテーマ

### 1週目：画面を作る基礎
- HTMLの基本
- CSSの基本
- Python基礎
- FastAPI導入
- テンプレート表示
- トップページ作成
- 復習

### 2週目：入力と表示を作る
- formの仕組み
- POST送信
- 一覧表示
- バリデーション
- CSS調整
- 画面整理
- 復習

### 3週目：データ保存を学ぶ
- SQLiteとは何か
- SQLAlchemy導入
- Create / Read
- Update / Delete
- エラー処理
- デザイン整理
- 復習

### 4週目：仕上げと公開準備
- Git / GitHub
- README作成
- 英語説明追加
- スクリーンショット撮影
- コード整理
- 最終確認
- 公開

---

## ファイル構成

```text
webapp_learning_materials/
├── README.md
├── requirements.txt
├── .gitignore
├── week1/
│   └── week1_worksheet.md
├── week2/
│   └── week2_worksheet.md
├── week3/
│   └── week3_worksheet.md
├── week4/
│   └── week4_worksheet.md
├── sample_app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── requirements.txt
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   └── edit.html
│   └── static/
│       └── style.css
└── assets/
    └── screenshots/
```

---

## 使い方

### 1. 必要なライブラリを入れる

```bash
pip install -r requirements.txt
```

### 2. サンプルアプリを起動する

```bash
cd sample_app
uvicorn main:app --reload
```

### 3. ブラウザで開く

```text
http://127.0.0.1:8000
```

---

## サンプルアプリについて

`sample_app` には、4週間の学習後にたどりつけるイメージとして、  
**FastAPI + HTML + CSS + SQLite + SQLAlchemy** を使った、やさしめのメモアプリ例を入れています。

できること：

- メモ登録
- 一覧表示
- 更新
- 削除
- SQLite保存

---

## English

This repository contains beginner-friendly learning materials for web app development.  
Students learn FastAPI, HTML, CSS, Python, SQLite, and SQLAlchemy by building a simple memo app.

---

## ライセンス

学習・社内教育・個人練習用として自由に調整して使えます。
