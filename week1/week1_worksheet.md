# 1週目ワークシート：画面を作る基礎

> 対象：WEBアプリ開発がはじめての学習者  
> 使用技術：FastAPI / HTML / CSS / Python  
> 学習期間：1週目（Day1〜Day7）

---

## このワークシートの使い方

この1週目では、WEBアプリを作るための土台を学びます。  
最初からむずかしいことを全部理解しなくても大丈夫です。  
まずは「見たことがある」「少し書ける」「まねして動かせる」を目標に進めましょう。

- **Dayごとに少しずつ進める**
- **サンプルコードは、まずそのまま写す**
- **練習問題で少しだけ自分で考える**
- **ふりかえりで理解を整理する**

---

# Day1：HTMLの基本

## 学習目標

- HTMLが「WEBページの骨組み」を作るものだとわかる
- 見出し、文章、リンク、画像、フォームなどの基本タグを使える
- 簡単な1ページを自分で書ける

## 学ぶこと

HTMLは、WEBページの中身を作るための言語です。  
たとえば、次のような役割があります。

- 見出しを書く
- 文章を書く
- リンクを作る
- 画像を表示する
- 入力フォームを置く

### よく使う基本タグ

| タグ | 意味 |
|---|---|
| `<h1>`〜`<h6>` | 見出し |
| `<p>` | 段落、文章 |
| `<a>` | リンク |
| `<img>` | 画像 |
| `<form>` | フォーム |
| `<input>` | 入力欄 |
| `<button>` | ボタン |
| `<ul>` / `<li>` | 箇条書き |

### HTMLの基本形

```html
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <title>はじめてのHTML</title>
</head>
<body>
    <h1>こんにちは</h1>
    <p>これはHTMLの練習です。</p>
</body>
</html>
```

## サンプルコード

```html
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <title>Day1 HTML練習</title>
</head>
<body>
    <h1>自己紹介ページ</h1>

    <h2>名前</h2>
    <p>わたしの名前は山田です。</p>

    <h2>好きなこと</h2>
    <ul>
        <li>読書</li>
        <li>ゲーム</li>
        <li>プログラミング学習</li>
    </ul>

    <h2>リンク</h2>
    <p>
        <a href="https://www.python.org/" target="_blank">Python公式サイトを見る</a>
    </p>

    <h2>画像</h2>
    <img src="https://via.placeholder.com/200" alt="サンプル画像">

    <h2>お問い合わせフォーム</h2>
    <form>
        <p>名前</p>
        <input type="text" name="name">

        <p>メッセージ</p>
        <input type="text" name="message">

        <br><br>
        <button type="submit">送信</button>
    </form>
</body>
</html>
```

## 練習問題

1. `<h1>` の文字を「自己紹介ページ」から「わたしのはじめてのWEBページ」に変更しましょう。
2. 好きなことを1つ追加しましょう。
3. リンクの文字を自分の好きな内容に変えましょう。
4. フォームに「メールアドレス」の入力欄を追加しましょう。

## 今日の課題

**自分の紹介ページを作りましょう。**

入れてほしいもの：

- ページタイトル
- 名前
- 自己紹介文
- 好きなもの3つ
- リンク1つ
- 画像1つ
- 入力フォーム1つ

## ふりかえり

- HTMLは何を作るためのものですか？
- `<h1>` と `<p>` の違いを説明できますか？
- リンクを作るタグは何でしたか？
- 入力欄を作るタグは何でしたか？

---

# Day2：CSSの基本

## 学習目標

- CSSが「見た目を整えるもの」だとわかる
- 文字サイズ、色、余白、枠線を変更できる
- HTMLにCSSを適用できる

## 学ぶこと

CSSは、WEBページのデザインを整えるための言語です。  
HTMLが骨組みなら、CSSは見た目の調整です。

### よく使うCSS

| 書き方 | 役割 |
|---|---|
| `color` | 文字の色 |
| `font-size` | 文字サイズ |
| `background-color` | 背景色 |
| `margin` | 外側の余白 |
| `padding` | 内側の余白 |
| `border` | 枠線 |
| `width` | 幅 |

### CSSの基本形

```css
h1 {
    color: blue;
    font-size: 32px;
}
```

## サンプルコード

### HTML

```html
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <title>Day2 CSS練習</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <h1>CSSの練習</h1>

    <p class="message">
        この文章の色や余白を変えてみましょう。
    </p>

    <div class="box">
        これは箱のデザインです。
    </div>

    <button>ボタン</button>
</body>
</html>
```

### CSS

```css
body {
    font-family: sans-serif;
    background-color: #f4f4f4;
    margin: 30px;
}

h1 {
    color: #2c3e50;
    font-size: 32px;
}

.message {
    color: #333333;
    font-size: 18px;
    margin-bottom: 20px;
}

.box {
    background-color: white;
    border: 1px solid #cccccc;
    padding: 20px;
    margin-bottom: 20px;
    width: 300px;
}

button {
    background-color: #4caf50;
    color: white;
    border: none;
    padding: 10px 16px;
}
```

## 練習問題

1. `h1` の文字色を好きな色に変えましょう。
2. `.box` の背景色を変えましょう。
3. `button` に枠線をつけましょう。
4. `body` の余白を `50px` に変えましょう。

## 今日の課題

**Day1で作った自己紹介ページにCSSを追加しましょう。**

やることの例：

- 背景色をつける
- 見出しの色を変える
- 自己紹介の部分を枠で囲む
- ボタンの見た目を整える

## ふりかえり

- CSSは何を整えるためのものですか？
- 文字の色を変えるプロパティは何ですか？
- 余白には `margin` と `padding` があります。違いは何ですか？
- HTMLにCSSを読み込むには何を書きますか？

---

# Day3：Python基礎

## 学習目標

- Pythonの基本文法を理解する
- 変数、条件分岐、繰り返し、関数を書ける
- FastAPI学習の前に必要なPythonの基礎を身につける

## 学ぶこと

FastAPIはPythonで作ります。  
そのため、まずはPythonの基本に慣れましょう。

### 変数

```python
name = "山田"
age = 20

print(name)
print(age)
```

### if文

```python
score = 80

if score >= 60:
    print("合格です")
else:
    print("不合格です")
```

### for文

```python
fruits = ["りんご", "みかん", "ぶどう"]

for fruit in fruits:
    print(fruit)
```

### 関数

```python
def greet(name):
    print(name + "さん、こんにちは")

greet("田中")
```

## サンプルコード

```python
title = "Python基礎"
count = 3

print(title)
print(count)

temperature = 28

if temperature >= 25:
    print("今日は暑いです")
else:
    print("今日はそれほど暑くありません")

numbers = [1, 2, 3, 4, 5]

for number in numbers:
    print(number)

def introduce(name, hobby):
    print("名前は" + name + "です。")
    print("趣味は" + hobby + "です。")

introduce("佐藤", "読書")
```

## 練習問題

1. 自分の名前を変数に入れて表示しましょう。
2. 数字を1つ変数に入れて、`10` 以上なら「大きい」、そうでなければ「小さい」と表示しましょう。
3. 好きな食べ物を3つリストに入れて、for文で表示しましょう。
4. `profile()` という関数を作って、自分の名前と好きなことを表示しましょう。

## 今日の課題

次の内容を持つPythonファイルを作りましょう。

- 自分の名前を表示する
- 年齢を表示する
- 点数によって「合格 / 不合格」を表示する
- 好きなことを3つ表示する
- 自己紹介をする関数を作る

## ふりかえり

- 変数は何のために使いますか？
- `if` 文はどんなときに使いますか？
- `for` 文はどんなときに使いますか？
- 関数を使うと何が便利ですか？

---

# Day4：FastAPI導入

## 学習目標

- FastAPIが何かを知る
- FastAPIを使う準備ができる
- 最小のWEBアプリを起動できる

## 学ぶこと

FastAPIは、PythonでWEBアプリを作るためのフレームワークです。  
フレームワークとは、開発を進めやすくするための便利な仕組みです。

今日はまず、最小のFastAPIアプリを動かします。

## サンプルコード

### インストール

```bash
pip install fastapi uvicorn
```

### `main.py`

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "こんにちは、FastAPI!"}
```

### 起動コマンド

```bash
uvicorn main:app --reload
```

### 表示確認

ブラウザで次のURLを開きます。

```text
http://127.0.0.1:8000
```

JSONという形式で、次のような表示が出れば成功です。

```json
{"message":"こんにちは、FastAPI!"}
```

## 練習問題

1. `message` の内容を好きな文章に変えましょう。
2. `/hello` というURLを追加して、別のメッセージを表示しましょう。
3. `/profile` というURLを追加して、自分の名前や趣味を表示してみましょう。

## 今日の課題

**自分だけの最小FastAPIアプリを作りましょう。**

入れてほしいURL：

- `/`
- `/hello`
- `/about`

それぞれ違うメッセージを返すようにしましょう。

## ふりかえり

- FastAPIは何のために使いますか？
- `@app.get("/")` は何を意味していますか？
- アプリを起動するコマンドは何でしたか？
- ブラウザで確認するURLは何でしたか？

---

# Day5：テンプレート表示

## 学習目標

- PythonからHTMLを表示する方法を理解する
- テンプレートという考え方を知る
- FastAPIでHTMLページを表示できる

## 学ぶこと

Day4では、文字データを返しました。  
Day5では、**HTMLファイルを画面として表示する方法**を学びます。

FastAPIでは、HTMLファイルをテンプレートとして使えます。  
テンプレートを使うと、PythonとHTMLを分けて書けるので、整理しやすくなります。

## サンプルコード

### フォルダ構成

```text
project/
├── main.py
└── templates/
    └── index.html
```

### インストール

```bash
pip install jinja2
```

### `main.py`

```python
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/")
def read_index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})
```

### `templates/index.html`

```html
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <title>テンプレート表示</title>
</head>
<body>
    <h1>はじめてのテンプレート表示</h1>
    <p>FastAPIからHTMLを表示しています。</p>
</body>
</html>
```

## 練習問題

1. `<h1>` の文字を変更しましょう。
2. `<p>` の文章を自分用に変えましょう。
3. `index.html` にリンクや箇条書きを追加しましょう。
4. 新しく `about.html` を作って、別ページも表示してみましょう。

## 今日の課題

**FastAPIからHTMLを表示するページを1つ作りましょう。**

ページの中に以下を入れましょう。

- タイトル
- 説明文
- 箇条書き
- リンク

## ふりかえり

- テンプレートとは何ですか？
- HTMLファイルはどのフォルダに入れましたか？
- `TemplateResponse()` は何をしていますか？
- なぜ `request` を渡しているのでしょうか。まずは「必要な決まり」として覚えられればOKです。

---

# Day6：トップページ作成

## 学習目標

- これまで学んだ内容を使って1つの画面を作れる
- HTMLとCSSを組み合わせて見やすいトップページを作れる
- FastAPIでトップページを表示できる

## 学ぶこと

今日は、1週目のまとめとして、WEBアプリの最初の画面を作ります。  
このページは今後の学習の土台になります。

### 例：トップページに入れるもの

- ページタイトル
- 説明文
- メニューリンク
- ボタン
- 簡単な紹介文

## サンプルコード

### フォルダ構成

```text
project/
├── main.py
├── static/
│   └── style.css
└── templates/
    └── index.html
```

### `main.py`

```python
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/")
def read_index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})
```

### `templates/index.html`

```html
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <title>わたしのWEBアプリ</title>
    <link rel="stylesheet" href="/static/style.css">
</head>
<body>
    <div class="container">
        <h1>わたしのWEBアプリ</h1>
        <p class="lead">
            FastAPI・HTML・CSS・Pythonを使って学習中です。
        </p>

        <h2>メニュー</h2>
        <ul>
            <li><a href="#">お知らせ</a></li>
            <li><a href="#">プロフィール</a></li>
            <li><a href="#">お問い合わせ</a></li>
        </ul>

        <button>はじめる</button>
    </div>
</body>
</html>
```

### `static/style.css`

```css
body {
    font-family: sans-serif;
    background-color: #f0f8ff;
    margin: 0;
    padding: 0;
}

.container {
    width: 80%;
    max-width: 700px;
    margin: 40px auto;
    background-color: white;
    padding: 30px;
    border: 1px solid #dddddd;
    border-radius: 8px;
}

h1 {
    color: #2c3e50;
}

.lead {
    font-size: 18px;
    margin-bottom: 20px;
}

ul {
    margin-bottom: 20px;
}

button {
    background-color: #3498db;
    color: white;
    border: none;
    padding: 10px 18px;
    border-radius: 4px;
}
```

## 練習問題

1. ページタイトルを自分の好きな内容に変えましょう。
2. 背景色を変更しましょう。
3. ボタンの文字を変更しましょう。
4. メニューを1つ追加しましょう。
5. 説明文を自分の学習テーマに合わせて変えましょう。

## 今日の課題

**自分だけのトップページを完成させましょう。**

入れてほしい内容：

- アプリ名
- 説明文
- メニュー3つ以上
- ボタン1つ
- CSSで見た目を整える

## ふりかえり

- HTML、CSS、FastAPIはそれぞれ何を担当していますか？
- `static` フォルダは何のために使いますか？
- トップページを表示するURLは何ですか？
- 自分のページで工夫したところはどこですか？

---

# Day7：復習

## 学習目標

- 1週目に学んだ内容を整理する
- わかったこと・まだあいまいなことを言葉にできる
- 2週目に向けて準備する

## 学ぶこと

復習は、「忘れないため」にとても大切です。  
1回で全部理解できなくても大丈夫です。  
今週は、次の4つにふれました。

- HTML
- CSS
- Python
- FastAPI

今日は、コードを書き直したり、説明できるか確かめたりして整理しましょう。

## サンプルコード

### 復習用のミニ確認コード

```python
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})
```

```html
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <title>復習ページ</title>
</head>
<body>
    <h1>1週目の復習</h1>
    <p>HTML・CSS・Python・FastAPIを学びました。</p>
</body>
</html>
```

## 練習問題

1. HTMLでよく使ったタグを3つ書きましょう。
2. CSSで見た目を変えるプロパティを3つ書きましょう。
3. Pythonで使った文法を3つ書きましょう。
4. FastAPIでページを表示する流れを、自分の言葉で説明してみましょう。

## 今日の課題

**1週目まとめシートを作りましょう。**

ノートやMarkdownに、次のことを書きましょう。

- できるようになったこと
- まだよくわからないこと
- もう一度練習したいこと
- 来週がんばりたいこと

## ふりかえり

次の質問に答えてみましょう。

- HTMLは何を作りますか？
- CSSは何を変えますか？
- Pythonは何をする言語ですか？
- FastAPIは何のために使いますか？
- 1週間の中で、いちばん楽しかった内容は何でしたか？
- いちばん難しかった内容は何でしたか？

---

# 1週目のまとめ

1週目では、WEBアプリを作るための最初の一歩として、次の内容を学びました。

- HTMLで画面の中身を作る
- CSSで見た目を整える
- Pythonで基本文法を学ぶ
- FastAPIでWEBアプリを起動する
- テンプレートでHTMLを表示する
- トップページを1つ作る

ここまでできれば、WEBアプリ作りの土台はできています。  
2週目では、フォーム送信や画面のつながりなど、より「アプリらしい動き」を学んでいけます。

---

# 提出チェックリスト

- [ ] Day1：HTMLの基本タグを使えた
- [ ] Day2：CSSで見た目を変えられた
- [ ] Day3：Pythonの基本文法を書けた
- [ ] Day4：FastAPIを起動できた
- [ ] Day5：HTMLテンプレートを表示できた
- [ ] Day6：トップページを作れた
- [ ] Day7：1週目の内容をふりかえった
