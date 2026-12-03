
import streamlit as st

# 페이지 기본 설정
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="centered"
)

# 앱 제목
st.title("💗 두근두근 급식실")
st.subheader("12월 3일 (목) 점심 메뉴 🍽️")

st.write("오늘 가장 마음에 드는 급식 메뉴에 하트를 눌러 보세요!")

st.divider()

# 오늘의 급식 메뉴
menus = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치"
]

# 메뉴별 하트 수를 처음에 0으로 설정
if "hearts" not in st.session_state:
    st.session_state.hearts = {menu: 0 for menu in menus}

# 메뉴를 한 줄씩 보여 주고 하트 버튼 만들기
for i, menu in enumerate(menus):

    # 메뉴 이름과 하트 버튼을 나란히 배치
    col1, col2 = st.columns([4, 1])

    with col1:
        st.write(f"🍴 {menu}")

    with col2:
        # 버튼을 누르면 해당 메뉴의 하트 수 증가
        if st.button(
            f"❤️ {st.session_state.hearts[menu]}",
            key=f"heart_{i}",
            use_container_width=True
        ):
            st.session_state.hearts[menu] += 1
            st.rerun()

st.divider()

# 가장 많은 하트를 받은 메뉴 확인
st.subheader("💌 오늘의 인기 메뉴")

max_hearts = max(st.session_state.hearts.values())

if max_hearts == 0:
    st.write("아직 하트를 받은 메뉴가 없어요!")
else:
    popular_menus = [
        menu for menu in menus
        if st.session_state.hearts[menu] == max_hearts
    ]

    for menu in popular_menus:
        st.write(f"🏆 {menu} - ❤️ {max_hearts}")
