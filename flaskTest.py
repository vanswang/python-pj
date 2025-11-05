import os
from flask import Flask

app = Flask(__name__)


@app.route("/")
def hello_world():
    return "Hello, World!"


@app.route("/test")
def test():
    return "test"


# 只有直接运行此文件时才执行
# 在其他文件导入时：from app import app
# 不会启动服务器，只是导入 app 实例
if __name__ == "__main__":
    # port = int(os.environ.get("PORT", 5508))
    app.run(host="0.0.0.0", port=5508)
