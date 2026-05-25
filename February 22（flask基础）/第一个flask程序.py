from flask import Flask

"""
Flask参数说明：
import_name Flask程序所在的包（模块），传入__name__即可
static_folder 静态文件储存的文件夹，可以不传，默认为static
static_url_path 静态文件访问路径，可以不传，默认为：/ + static_folder
template_folder 模板文件储存的文件夹，可以不传，默认为templates

"""
app = Flask(__name__)


@app.route('/')
def index():
    return "HelloWorld"


if __name__ == '__main__':
    app.run()
