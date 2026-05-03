from flask import Flask, render_template, request
import random

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    fortune = None  # 画面に表示する文字を入れる変数
    
    if request.method == "POST":
        # 1から100までのランダムな数字を作る
        score = random.randint(1, 100)
        
        # ユーザーが提案してくれた条件分岐！
        if score >= 80:
            fortune = "大吉"
        elif score >= 50:
            fortune = "中吉"
        elif score >= 30:
            fortune = "小吉"
        else:
            fortune = "凶"
            
    # fortune という名前で HTML に送る
    return render_template("index.html", result=fortune)

if __name__ == "__main__":
    app.run(debug=True, port=8888)