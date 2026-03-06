from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return "<h1>Hello, World!</h1><p>如果你看到了这行字，说明你的内网穿透成功了！</p>"

if __name__ == '__main__':
    # host='0.0.0.0' 表示允许来自所有网卡的连接
    # port=3000 强制指定监听 3000 端口
    app.run(host='0.0.0.0', port=3000)