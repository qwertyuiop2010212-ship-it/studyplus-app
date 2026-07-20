import streamlit as st
import re

st.title("📚 Studyplus コピペ勉強時間集計ツール")
st.caption("Studyplusの履歴テキストを貼り付けるだけで、合計時間を自動計算します")

def parse_time_to_minutes(text: str) -> int:
    total_minutes = 0
    
    # パターン1: 「〇時間〇分」
    matches_hm = re.findall(r'(\d+)\s*時間\s*(\d+)\s*分', text)
    for h, m in matches_hm:
        total_minutes += int(h) * 60 + int(m)
        
    # パターン2: 「〇時間」（分なし）
    matches_h_only = re.findall(r'(\d+)\s*時間(?!\s*\d+\s*分)', text)
    for h in matches_h_only:
        total_minutes += int(h) * 60
        
    # パターン3: 「〇分」（時間なし）
    matches_m_only = re.findall(r'(?<!時間\s*)(\d+)\s*分', text)
    for m in matches_m_only:
        total_minutes += int(m)

    return total_minutes

# 入力エリア
input_text = st.text_area(
    "Studyplusの「タイムライン」や「レポート」のテキストをコピーしてここに貼り付けてください：",
    height=250,
    placeholder="例:\n数学青チャート 1時間30分\n物理 45分"
)

# 集計ボタン
if st.button("合計時間を計算する"):
    if not input_text.strip():
        st.warning("テキストを貼り付けてください。")
    else:
        total_minutes = parse_time_to_minutes(input_text)
        total_hours = total_minutes // 60
        remaining_minutes = total_minutes % 60
        
        st.success("計算が完了しました！")
        st.metric(
            label="合計勉強時間", 
            value=f"{total_hours} 時間 {remaining_minutes} 分"
        )