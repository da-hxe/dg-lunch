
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

st.write("마음에 드는 메뉴에 좋아요 또는 싫어요를 눌러 보세요!")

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

# 좋아요와 싫어요 수 초기화
if "votes" not in st.session_state:
    st.session_state.votes = {
        menu: {"like": 0, "dislike": 0}
        for menu in menus
    }

# 메뉴 목록 출력
st.subheader("🍴 오늘의 급식 메뉴")

for i, menu in enumerate(menus):

    col1, col2, col3 = st.columns([3, 1, 1])

    with col1:
        st.write(f"**{menu}**")

    with col2:
        # 좋아요 버튼
        if st.button(
            f"❤️ {st.session_state.votes[menu]['like']}",
            key=f"like_{i}",
            use_container_width=True
        ):
            st.session_state.votes[menu]["like"] += 1
            st.rerun()

    with col3:
        # 싫어요 버튼
        if st.button(
            f"💔 {st.session_state.votes[menu]['dislike']}",
            key=f"dislike_{i}",
            use_container_width=True
        ):
            st.session_state.votes[menu]["dislike"] += 1
            st.rerun()

st.divider()

# 좋아요가 가장 많은 메뉴 표시
st.subheader("🏆 오늘의 인기 메뉴")

max_likes = max(
    st.session_state.votes[m]["like"] for m in menus
)

if max_likes == 0:
    st.write("아직 좋아요를 받은 메뉴가 없어요!")
else:
    for menu in menus:
        if st.session_state.votes[menu]["like"] == max_likes:
            st.write(
                f"❤️ {menu} "
                f"({max_likes}표)"
            )

st.divider()

# 싫어요가 가장 많은 메뉴 표시
st.subheader("💔 오늘의 비인기 메뉴")

max_dislikes = max(
    st.session_state.votes[m]["dislike"] for m in menus
)

if max_dislikes == 0:
    st.write("아직 싫어요를 받은 메뉴가 없어요!")
else:
    for menu in menus:
        if st.session_state.votes[menu]["dislike"] == max_dislikes:
            st.write(
                f"💔 {menu} "
                f"({max_dislikes}표)"
            )

st.divider()

# 전체 투표 현황
st.subheader("📊 전체 투표 현황")

for menu in menus:
    like = st.session_state.votes[menu]["like"]
    dislike = st.session_state.votes[menu]["dislike"]

    st.write(f"**{menu}**")
    st.write(f"❤️ 좋아요 {like}개 | 💔 싫어요 {dislike}개")
