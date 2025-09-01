from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

# 新增的聊天 API 端點
@app.route('/chat', methods=['POST'])
def chat():
    # 從前端獲取用戶發送的訊息
    user_message = request.json.get('message', '')

    # --- AI 大腦（第三幕才會換成真正的 AI）---
    # 目前，我們先用一個預設的劇本來回覆
    if "IPO" in user_message.upper():
        ai_reply = "啊，IPO... 就像話劇的第五幕，大家都期待，但通常只會帶來更多的混亂。你還想聊聊劇中的哪個角色？"
    else:
        ai_reply = f"你提到了 '{user_message}'？這讓我想起了劇中主角在路演前夜修復 bug 的情景... 真是驚心動魄！"
    # -----------------------------------------

    # 將 AI 的回覆包裝成 JSON 格式並傳回前端
    return jsonify({'reply': ai_reply})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)