# 2週目ワークシート：入力と表示を作る

> 目標：フォームから送信した内容を受け取り、画面に表示できるようになる

---

## 今週のゴール

2週目では、WEBアプリに「入力」と「表示」の動きを追加します。  
ただ画面を表示するだけでなく、**ユーザーが入力した内容を受け取り、画面に見せる**ことを学びます。

この週の終わりには、簡単なメモアプリやToDoアプリの入り口になる機能を作れるようになることを目指します。

---

# Day1：formの仕組み

## 学習目標

- formの役割がわかる
- `input` と `button` を使って入力フォームを作れる
- `name` 属性が何に使われるか理解する

## 学ぶこと

フォームは、ユーザーが入力した内容を送るためのしくみです。  
とくに大切なのが **`name` 属性** です。  
Python側では、この `name` を目印にして値を受け取ります。

## サンプルコード

```html
<form action="/submit" method="post">
    <label>タイトル</label>
    <input type="text" name="title">

    <label>内容</label>
    <input type="text" name="content">

    <button type="submit">送信</button>
</form>
```

## 練習問題

1. `title` の入力欄を `memo_title` に変えてみましょう。
2. `content` の代わりに `memo_body` を使ってみましょう。
3. ボタンの文字を「登録する」に変えましょう。

## 今日の課題

タイトルと内容を入力できる、メモ登録フォームを1つ作りましょう。

## ふりかえり

- formは何のために使いますか？
- `name` 属性は何のために必要ですか？
- `button type="submit"` は何をしますか？

---

# Day2：POST送信

## 学習目標

- POST送信の意味がわかる
- フォームから送った値をFastAPIで受け取れる
- `Form(...)` を使った受け取り方を学ぶ

## 学ぶこと

フォームで入力した内容は、FastAPIで受け取れます。  
このとき使うのが `POST` と `Form(...)` です。

## サンプルコード

```python
from fastapi import FastAPI, Form

app = FastAPI()

@app.post("/submit")
def submit_memo(title: str = Form(...), content: str = Form(...)):
    return {
        "title": title,
        "content": content
    }
```

## 練習問題

1. `title` を `memo_title` に変えて、HTML側も合わせましょう。
2. 戻り値に `"message": "受け取りました"` を追加しましょう。
3. `name` という入力欄を追加して受け取ってみましょう。

## 今日の課題

フォームから送ったタイトルと内容をFastAPIで受け取り、JSONで表示してみましょう。

## ふりかえり

- POST送信はどんなときに使いますか？
- `Form(...)` は何をしていますか？
- HTMLの `name` と Pythonの引数名はどう関係していますか？

---

# Day3：一覧表示

## 学習目標

- データを複数並べて表示する考え方がわかる
- Pythonのリストをテンプレートに渡せる
- `for` を使って一覧表示できる

## 学ぶこと

ToDoアプリやメモアプリでは、登録した内容を一覧で見られることが大切です。  
今日は、Pythonで用意したデータをHTMLに表示します。

## サンプルコード

### `main.py`

```python
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")

memos = [
    {"title": "買い物", "content": "牛乳を買う"},
    {"title": "勉強", "content": "FastAPIを復習する"},
]

@app.get("/")
def index(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "memos": memos}
    )
```

### `templates/index.html`

```html
<h1>メモ一覧</h1>

<ul>
    {% for memo in memos %}
        <li>
            <strong>{{ memo.title }}</strong>：{{ memo.content }}
        </li>
    {% endfor %}
</ul>
```

## 練習問題

1. メモを1件追加しましょう。
2. `title` の前に番号をつけてみましょう。
3. `<ul>` をカード風の `<div>` に変えてみましょう。

## 今日の課題

タイトルと内容を3件以上持つメモ一覧ページを作りましょう。

## ふりかえり

- 一覧表示はどんなアプリで役立ちますか？
- `for` はテンプレートの中で何をしていますか？
- Pythonのリストは画面でどう使われていますか？

---

# Day4：バリデーション

## 学習目標

- 未入力チェックの意味がわかる
- 入力ミスを減らす考え方を知る
- 簡単なバリデーションを自分で書ける

## 学ぶこと

ユーザーが何も入力せずに送信することがあります。  
そんなときに、入力内容を確認する処理が **バリデーション** です。

## サンプルコード

```python
from fastapi import FastAPI, Form

app = FastAPI()

@app.post("/submit")
def submit_memo(title: str = Form(...), content: str = Form(...)):
    if title.strip() == "" or content.strip() == "":
        return {"error": "未入力の項目があります"}

    return {"message": "登録できました"}
```

## 練習問題

1. タイトルだけ未入力でもメッセージを出すようにしましょう。
2. 内容が5文字未満ならエラーを出してみましょう。
3. メッセージをわかりやすい日本語に変えましょう。

## 今日の課題

未入力チェックつきのメモ登録処理を作りましょう。

## ふりかえり

- バリデーションはなぜ必要ですか？
- `strip()` は何をしていますか？
- エラーがあるときに、どんなメッセージだと親切ですか？

---

# Day5：CSS調整

## 学習目標

- フォームの見た目を整えられる
- ボタンや入力欄にCSSを当てられる
- 使いやすい画面を意識できる

## 学ぶこと

入力フォームは、見やすいだけでなく、使いやすさも大切です。  
今日はフォームまわりの見た目を整えます。

## サンプルコード

```css
form {
    background-color: white;
    padding: 24px;
    border: 1px solid #dddddd;
    border-radius: 8px;
    max-width: 500px;
}

input {
    width: 100%;
    padding: 10px;
    margin-bottom: 16px;
    border: 1px solid #cccccc;
    border-radius: 4px;
}

button {
    background-color: #2563eb;
    color: white;
    border: none;
    padding: 10px 16px;
    border-radius: 4px;
}
```

## 練習問題

1. 入力欄の幅を変えてみましょう。
2. ボタンの色を好きな色に変えましょう。
3. フォーム全体に影や余白を追加してみましょう。

## 今日の課題

登録フォームを見やすいデザインに整えましょう。

## ふりかえり

- 入力フォームで見やすさはなぜ大切ですか？
- 入力欄とボタンで、どんなCSSをよく使いましたか？
- 自分で工夫した見た目はどこですか？

---

# Day6：画面整理

## 学習目標

- 1ページの中の情報を整理できる
- 見出し、説明、フォーム、一覧の配置を考えられる
- ページを読みやすくできる

## 学ぶこと

アプリが少し動くようになると、次に大切なのは「見やすく並べること」です。  
今日は、ページの中の要素を整理します。

## サンプルコード

```html
<div class="container">
    <h1>かんたんメモアプリ</h1>
    <p>タイトルと内容を入力して登録できます。</p>

    <section>
        <h2>新しいメモを登録</h2>
        <!-- フォーム -->
    </section>

    <section>
        <h2>登録済みメモ一覧</h2>
        <!-- 一覧 -->
    </section>
</div>
```

## 練習問題

1. ページに説明文を追加しましょう。
2. フォームと一覧の見出しを分けましょう。
3. `container` を使って中央寄せにしてみましょう。

## 今日の課題

「タイトル」「説明」「フォーム」「一覧」がわかりやすい1ページを作りましょう。

## ふりかえり

- 見やすい画面には何が必要ですか？
- どの部分を分けるとページが理解しやすくなりますか？
- 今日のページで改善できそうな点はどこですか？

---

# Day7：復習

## 学習目標

- 2週目の内容を整理する
- フォーム送信から一覧表示までの流れを説明できる
- 3週目のデータ保存学習につなげる

## 学ぶこと

2週目では、ユーザーが入力した内容を受け取り、表示する流れを学びました。  
これは、今後SQLiteに保存するときの大事な土台になります。

## サンプルコード

```python
memos = []

@app.post("/create")
def create_memo(title: str = Form(...), content: str = Form(...)):
    memos.append({"title": title, "content": content})
    return {"message": "登録しました"}
```

## 練習問題

1. formの流れを、HTML → FastAPI → 表示 の順で説明してみましょう。
2. `name` 属性と `Form(...)` の関係を説明してみましょう。
3. 未入力チェックの例を1つ書いてみましょう。

## 今日の課題

2週目まとめメモを作りましょう。

- できるようになったこと
- 苦手なこと
- 来週やりたいこと

## ふりかえり

- 入力フォームを作れるようになりましたか？
- 送信した値を受け取れるようになりましたか？
- 一覧表示の流れを説明できますか？
