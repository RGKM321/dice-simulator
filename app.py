from flask import Flask, render_template, request
import random

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        try:
            # フォームから入力を受け取る
            trials = int(request.form["trials"])
            target = int(request.form["target"])

            # 入力値の確認
            if not 1 <= trials <= 1000000:
                raise ValueError("試行回数は1～1000000で指定してください。")

            if not 1 <= target <= 6:
                raise ValueError("出したい目は1～6で指定してください。")

            # サイコロを振るシミュレーション
            counts = [0] * 6

            for _ in range(trials):
                dice = random.randint(1, 6)
                counts[dice - 1] += 1

            # 確率の計算
            actual_count = counts[target - 1]
            actual_probability = actual_count / trials * 100
            theoretical_probability = 100 / 6

            result = {
                "trials": trials,
                "target": target,
                "count": actual_count,
                "actual": actual_probability,
                "theoretical": theoretical_probability,
                "counts": counts
            }

        except ValueError as e:
            result = {"error": str(e)}

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run()