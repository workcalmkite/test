import streamlit as st

st.set_page_config(
    page_title="최혜윤의 자기소개",
    page_icon="🌸",
    layout="centered"
)

st.markdown("""
<style>
body{
    background: linear-gradient(135deg,#ffd6e8,#d9f0ff);
}
.main{
    background:white;
    border-radius:20px;
    padding:30px;
}
h1{
    color:#ff4f81;
    text-align:center;
}
.info{
    font-size:20px;
    line-height:2;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<h1>🌸 안녕하세요! 🌸</h1>", unsafe_allow_html=True)

st.markdown("## 저는 **최혜윤**입니다.")

st.write("---")

st.markdown("""
### 🏫 학교
방배중학교

### 🎂 출생
2013년생

### 🍦 좋아하는 음식
아이스크림

### 😊 자기소개
안녕하세요!

저는 **방배중학교**에 다니는 **최혜윤**입니다.

2013년에 태어났고 새로운 것을 배우는 것을 좋아합니다.

제가 가장 좋아하는 음식은 **🍦 아이스크림**입니다.

앞으로도 즐겁게 공부하고 다양한 경험을 하며 성장하고 싶습니다.
""")

st.success("방문해 주셔서 감사합니다! 😊")
