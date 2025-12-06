import streamlit as st
from openai import OpenAI

# --- 1. 配置区域 (请在此处填入你的 DeepSeek API Key) ---
DEEPSEEK_API_KEY = "sk-dbb5e58d742b4f58a59834464104a4a4"  # <--- 替换为你的真实 Key
DEEPSEEK_BASE_URL = "https://api.deepseek.com"  # DeepSeek 官方接口地址

# 初始化客户端
client = OpenAI(
    api_key=DEEPSEEK_API_KEY,
    base_url=DEEPSEEK_BASE_URL
)


# --- 2. 模拟语音转文字模块 (ASR) ---
def transcribe_audio(uploaded_file):
    """
    模拟将音频转换为文本。
    未来接入 Whisper 后，这里会变成真正的识别代码。
    目前为了演示流程，我们假设学生说了一句酒店入住的阿语。
    """
    # 模拟识别结果： "你好，我想预订一个房间，有两个晚上。"
    dummy_text = "مرحبا، أريد حجز غرفة لمدة ليلتين من فضلك."
    return dummy_text


# --- 3. 核心评分逻辑 (针对酒店场景优化) ---
def evaluate_text(arabic_text):
    """
    调用 DeepSeek API，以“酒店服务培训师”的身份进行评分
    """
    # 这里的提示词 (Prompt) 专门为了你的课题进行了定制
    system_prompt = """
    你原本是资深的阿拉伯语教授，现在担任高端酒店的阿语服务培训专家。
    你的任务是评价学生在“酒店服务场景”下的口语表现。

    请基于以下标准进行评分和反馈：
    1. **职业素养**：是否使用了得体的敬语和商务礼仪词汇？
    2. **语法准确性**：指出具体的语法错误。
    3. **场景适配度**：这句话在酒店前台/客房服务场景中是否自然？

    请按以下格式输出报告（使用中文回答，但引用阿语原文）：
    * **总体评分** (0-100分)
    * **语法纠错**
    * **地道表达建议** (如何说得更像专业酒店人员)
    * **综合点评**
    """

    user_prompt = f"学生在模拟酒店对话时说了这句话：{arabic_text}"

    try:
        response = client.chat.completions.create(
            model="deepseek-chat",  # 确保你的账号有访问该模型的权限
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            stream=False
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"❌ 调用 DeepSeek API 出错: {e}\n(请检查 API Key 是否正确，或网络是否通畅)"


# --- 4. 页面 UI 设计 ---
def main():
    # 设置网页标签页标题
    st.set_page_config(page_title="阿拉伯语教学辅助系统", layout="centered")

    # --- 标题区域 ---
    st.title("🎙️ 阿拉伯语口语 AI 评分系统")

    # 课题名称展示 (你的核心需求)
    st.markdown("""
    #### 基于课题《人工智能赋能阿拉伯语酒店场景会话教学资源建设与产教协同研究》
    """)

    st.divider()  # 分割线

    # --- 操作区域 ---
    st.info("💡 场景说明：请上传学生模拟 **“酒店入住/咨询”** 的录音文件。")

    # 文件上传器
    uploaded_file = st.file_uploader("点击上传录音 (支持 MP3, WAV)", type=["mp3", "wav", "m4a"])

    if uploaded_file is not None:
        # 显示音频播放器，方便老师试听
        st.audio(uploaded_file, format='audio/mp3')

        # 评分按钮
        if st.button("开始智能评分"):
            # 1. 显示语音转文字过程
            with st.spinner('正在进行语音识别 (Simulating ASR)...'):
                transcribed_text = transcribe_audio(uploaded_file)
                st.subheader("1. 语音识别结果")
                st.text_area("学生口语文本：", transcribed_text, height=80)

            # 2. 显示 DeepSeek 评分过程
            with st.spinner('AI 正在基于“酒店服务标准”进行打分...'):
                evaluation = evaluate_text(transcribed_text)
                st.subheader("2. 教学评价报告")
                st.markdown(evaluation)

                st.success("✅ 分析完成！")


# --- 程序入口 ---
if __name__ == "__main__":
    main()