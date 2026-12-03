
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

st.write("오늘 가장 마음에 드는 메뉴에 좋아요 또는 싫어요를 눌러 보세요!")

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

# 좋아요와 싫어요 수를 처음에 0으로 설정
if "votes" not in st.session_state:
    st.session_state.votes = {
        menu: {"like": 0, "dislike": 0}
        for menu in menus
    }

# 메뉴 정렬
# 좋아요가 많고 싫어요가 적은 메뉴가 위로 올라감
sorted_menus = sorted(
    enumerate(menus),
    key=lambda item: (
        -st.session_state.votes[item[1]]["like"],
        st.session_state.votes[item[1]]["dislike"],
        item[0]
    )
)

# 투표 안내
st.subheader("🍴 오늘의 급식 메뉴")

# 정렬된 순서대로 메뉴 출력
for original_index, menu in sorted_menus:

    # 메뉴 이름, 좋아요 버튼, 싫어요 버튼 배치
    col1, col2, col3 = st.columns([3, 1, 1])

    with col1:
        st.write(f"**{menu}**")

    with col2:
        # 좋아요 버튼
        if st.button(
            f"❤️ {st.session_state.votes[menu]['like']}",
            key=f"like_{original_index}",
            use_container_width=True
        ):
            st.session_state.votes[menu]["like"] += 1
            st.rerun()

    with col3:
        # 싫어요 버튼
        if st.button(
            f"💔 {st.session_state.votes[menu]['dislike']}",
            key=f"dislike_{original_index}",
            use_container_width=True
        ):
            st.session_state.votes[menu]["dislike"] += 1
            st.rerun()

st.divider()

# 인기 메뉴 확인
st.subheader("🏆 오늘의 인기 메뉴")

max_likes = max(
    st.session_state.votes[menu]["like"]
    for menu in menus
)

if max_likes == 0:
    st.write("아직 좋아요를 받은 메뉴가 없어요!")
else:
    for menu in menus:
        if st.session_state.votes[menu]["like"] == max_likes:
            st.write(
                f"❤️ {menu} "
                f"({st.session_state.votes[menu]['like']}표)"
            )

# 투표 현황
st.divider()
st.subheader("📊 전체 투표 현황")

for menu in menus:
    like = st.session_state.votes[menu]["like"]
    dislike = st.session_state.votes[menu]["dislike"]

    st.write(f"**{menu}**")
    st.write(f"❤️ 좋아요 {like}개  |  💔 싫어요 {dislike}개")

    for menu in popular_menus:
        st.write(f"🏆 {menu} - ❤️ {max_hearts}")
