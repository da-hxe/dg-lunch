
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

# 투표 수 초기화
if "votes" not in st.session_state:
    st.session_state.votes = {
        menu: {"like": 0, "dislike": 0}
        for menu in menus
    }

# 급식 메뉴와 투표 버튼 출력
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

# 인기 메뉴와 비인기 메뉴를 저장할 리스트
popular_menus = []
unpopular_menus = []

# 각 메뉴의 좋아요와 싫어요 수 비교
for menu in menus:

    like = st.session_state.votes[menu]["like"]
    dislike = st.session_state.votes[menu]["dislike"]

    # 좋아요가 더 많으면 인기 메뉴
    if like > dislike:
        popular_menus.append(menu)

    # 싫어요가 더 많으면 비인기 메뉴
    elif dislike > like:
        unpopular_menus.append(menu)

# 오늘의 인기 메뉴 출력
st.subheader("🏆 오늘의 인기 메뉴")

if popular_menus:
    for menu in popular_menus:
        like = st.session_state.votes[menu]["like"]
        dislike = st.session_state.votes[menu]["dislike"]

        st.write(f"❤️ **{menu}**")
        st.caption(f"좋아요 {like}표 / 싫어요 {dislike}표")
else:
    st.write("아직 인기 메뉴가 없어요!")

st.divider()

# 오늘의 비인기 메뉴 출력
st.subheader("💔 오늘의 비인기 메뉴")

if unpopular_menus:
    for menu in unpopular_menus:
        like = st.session_state.votes[menu]["like"]
        dislike = st.session_state.votes[menu]["dislike"]

        st.write(f"💔 **{menu}**")
        st.caption(f"좋아요 {like}표 / 싫어요 {dislike}표")
else:
    st.write("아직 비인기 메뉴가 없어요!")

st.divider()

# 전체 투표 현황
st.subheader("📊 전체 투표 현황")

for menu in menus:

    like = st.session_state.votes[menu]["like"]
    dislike = st.session_state.votes[menu]["dislike"]

    st.write(f"**{menu}**")
    st.write(f"❤️ 좋아요 {like}표 | 💔 싫어요 {dislike}표")

