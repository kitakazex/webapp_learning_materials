# 3週目ワークシート：データ保存を学ぶ

> 目標：SQLiteとSQLAlchemyを使って、登録・表示・更新・削除ができるようになる

---

## 今週のゴール

3週目では、メモやToDoを**一時的な表示**ではなく、**保存して使える状態**にしていきます。  
この週の学習で、学習用アプリが「ちゃんとしたアプリ」に近づきます。

---

# Day1：SQLiteとは何か

## 学習目標

- データベースの役割がわかる
- SQLiteの特徴を知る
- ファイル保存との違いをイメージできる

## 学ぶこと

データベースは、情報を整理して保存するための仕組みです。  
SQLiteは、1つのファイルとして使える、初心者にも扱いやすいデータベースです。

### SQLiteが向いている場面

- 学習用アプリ
- 小さな業務アプリ
- 個人開発
- プロトタイプ作成

## サンプルコード

```python
import sqlite3

conn = sqlite3.connect("memo.db")
print("データベースに接続しました")
conn.close()
```

## 練習問題

1. `memo.db` を `todo.db` に変えてみましょう。
2. SQLiteが「1つのファイル」で使えることのメリットを書いてみましょう。

## 今日の課題

「データベースを使う理由」を自分の言葉で3行ほど書きましょう。

## ふりかえり

- データベースは何のために使いますか？
- SQLiteはどんな特徴がありますか？
- メモアプリで保存が必要な理由は何ですか？

---

# Day2：SQLAlchemy導入

## 学習目標

- SQLAlchemyの役割を知る
- PythonからDBを扱う準備ができる
- モデルの考え方を知る

## 学ぶこと

SQLAlchemyは、Pythonでデータベースを扱いやすくするための道具です。  
テーブルをPythonのクラスのように書けます。

## サンプルコード

```python
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base

DATABASE_URL = "sqlite:///./memo.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
Base = declarative_base()

class Memo(Base):
    __tablename__ = "memos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)

Base.metadata.create_all(bind=engine)
```

## 練習問題

1. `Memo` を `Todo` に変えてみましょう。
2. `content` を `body` に変えてみましょう。
3. `done` のような状態項目が必要か考えてみましょう。

## 今日の課題

メモを保存するためのモデルを1つ作りましょう。

## ふりかえり

- SQLAlchemyは何を助けてくれますか？
- `Base.metadata.create_all()` は何をしていますか？
- モデルは何の設計図ですか？

---

# Day3：Create / Read

## 学習目標

- データの登録ができる
- 保存したデータを一覧表示できる
- DBから読む流れを理解する

## 学ぶこと

今日は、CRUDのうち **Create（作成）** と **Read（表示）** を行います。

## サンプルコード

```python
from sqlalchemy.orm import sessionmaker

SessionLocal = sessionmaker(bind=engine)

db = SessionLocal()

new_memo = Memo(title="買い物", content="卵を買う")
db.add(new_memo)
db.commit()

memo_list = db.query(Memo).all()
for memo in memo_list:
    print(memo.title, memo.content)

db.close()
```

## 練習問題

1. 2件以上登録して表示してみましょう。
2. タイトルだけ表示するコードに変えてみましょう。
3. 一覧をHTMLで表示する流れを考えてみましょう。

## 今日の課題

登録フォームから受け取ったメモをDBに保存し、一覧ページに表示しましょう。

## ふりかえり

- `add()` と `commit()` の役割は何ですか？
- `query(...).all()` は何をしていますか？
- 一覧表示はどこからデータを取っていますか？

---

# Day4：Update / Delete

## 学習目標

- データの更新と削除ができる
- IDを使って対象を決める流れがわかる
- CRUDの全体像を理解する

## 学ぶこと

今日は **Update（更新）** と **Delete（削除）** を学びます。

## サンプルコード

```python
memo = db.query(Memo).filter(Memo.id == 1).first()
if memo:
    memo.title = "買い物リスト"
    db.commit()
```

```python
memo = db.query(Memo).filter(Memo.id == 1).first()
if memo:
    db.delete(memo)
    db.commit()
```

## 練習問題

1. `content` も更新してみましょう。
2. 存在しないIDのときどうなるか考えてみましょう。
3. 削除前に確認メッセージが必要か考えてみましょう。

## 今日の課題

編集ボタンと削除ボタンをつけて、1件のメモを更新・削除できるようにしましょう。

## ふりかえり

- 更新と削除では、まず何を探しますか？
- `first()` は何を返しますか？
- CRUDの4つを言えますか？

---

# Day5：エラー処理

## 学習目標

- エラー処理の考え方を知る
- 例外が起きても落ちにくい書き方を学ぶ
- ユーザーにやさしいメッセージを考えられる

## 学ぶこと

アプリでは、思わぬ入力やデータの不整合でエラーが出ることがあります。  
そんなとき、画面が止まりにくくする工夫が必要です。

## サンプルコード

```python
try:
    new_memo = Memo(title=title, content=content)
    db.add(new_memo)
    db.commit()
except Exception:
    db.rollback()
    return {"error": "保存中にエラーが発生しました"}
finally:
    db.close()
```

## 練習問題

1. エラー時の文章をやさしい日本語に変えましょう。
2. `rollback()` の意味を調べてみましょう。
3. 更新時にも `try` を使う形を考えてみましょう。

## 今日の課題

登録処理または更新処理にエラー対策を入れましょう。

## ふりかえり

- なぜエラー処理が必要ですか？
- `except` と `finally` は何をしていますか？
- ユーザー向けのエラーメッセージで大切なことは何ですか？

---

# Day6：デザイン整理

## 学習目標

- CRUD画面の見た目を整えられる
- ボタンの役割ごとに見た目を変えられる
- 使いやすい配置を意識できる

## 学ぶこと

機能が増えると、見た目も大切になります。  
編集・削除・登録がわかりやすい画面を目指します。

## サンプルコード

```css
.memo-card {
    background: white;
    border: 1px solid #dddddd;
    border-radius: 8px;
    padding: 16px;
    margin-bottom: 16px;
}

.actions a,
.actions button {
    margin-right: 8px;
}
```

## 練習問題

1. 編集ボタンと削除ボタンの色を分けましょう。
2. カードの余白を広げてみましょう。
3. 一覧を見やすい並びに調整しましょう。

## 今日の課題

登録・一覧・編集・削除がわかりやすいページデザインに整えましょう。

## ふりかえり

- ボタンの見た目を分ける意味は何ですか？
- どんな配置だと操作しやすいですか？
- 自分の画面で改善したい点はありますか？

---

# Day7：復習

## 学習目標

- CRUDの流れを整理する
- DB保存ありのアプリの流れを説明できる
- 4週目の公開準備につなげる

## 学ぶこと

3週目では、保存・表示・更新・削除まで進みました。  
ここまでくると、ミニアプリとしてかなり形になっています。

## サンプルコード

```text
Create  → 登録する
Read    → 一覧表示する
Update  → 内容を直す
Delete  → 消す
```

## 練習問題

1. CRUDの4つを自分の言葉で説明しましょう。
2. DB保存がない場合との違いを書いてみましょう。
3. どの処理が一番むずかしかったか書いてみましょう。

## 今日の課題

3週目まとめメモを作りましょう。

- できたこと
- 難しかったこと
- 復習したいこと
- 4週目で仕上げたいこと

## ふりかえり

- 保存できるアプリに近づきましたか？
- 更新と削除の流れを説明できますか？
- DBを使う意味を説明できますか？
