import json
import os
import csv
from datetime import datetime
from aqt import mw, gui_hooks
from aqt.utils import showInfo


##这是ANKI的自定义插件,请在ANKI插件文件夹下新建一个文件夹,把这个代码拖过去然后重命名为__init__.py
## 改成你自己的
LOG_DIR = "D:/PTE_LOG"
LOG_FILE = os.path.join(LOG_DIR, "pte_errors.csv")

def on_js_message(handled, message, context):
    if not message.startswith("log_error:"):
        return handled

    try:
        json_data = message[len("log_error:"):]
        data = json.loads(json_data)
        if not os.path.exists(LOG_DIR):
            os.makedirs(LOG_DIR)

        file_exists = os.path.isfile(LOG_FILE)
        with open(LOG_FILE, 'a', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f)
            if not file_exists:
                writer.writerow(['时间', '目标词汇', '用户输入', '错误类型'])
            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                data.get('target', ''),
                data.get('user_input', ''),
                data.get('error_type', '')
            ])
    except Exception as e:
        showInfo(f"插件写入失败: {str(e)}")
    return (True, None)

gui_hooks.webview_did_receive_js_message.append(on_js_message)