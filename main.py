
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

# 메뉴별 이미지 주소
menu_images = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"
}

# 좋아요와 싫어요 수 초기화
if "votes" not in st.session_state:
    st.session_state.votes = {
        menu: {"like": 0, "dislike": 0}
        for menu in menus
    }

# 급식 메뉴와 투표 버튼 출력
st.subheader("🍴 오늘의 급식 메뉴")

for i, menu in enumerate(menus):

    # 메뉴 사진, 이름, 버튼을 배치할 공간 만들기
    col1, col2, col3, col4 = st.columns([1, 2.5, 1, 1])

    with col1:
        # 메뉴 사진 표시
        st.image(
            menu_images[menu],
            width=75
        )

    with col2:
        # 메뉴 이름 표시
        st.write(f"**{menu}**")

    with col3:
        # 좋아요 버튼
        if st.button(
            f"❤️ {st.session_state.votes[menu]['like']}",
            key=f"like_{i}",
            use_container_width=True
        ):
            st.session_state.votes[menu]["like"] += 1
            st.rerun()

    with col4:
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

        col1, col2 = st.columns([1, 4])

        with col1:
            st.image(menu_images[menu], width=65)

        with col2:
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

        col1, col2 = st.columns([1, 4])

        with col1:
            st.image(menu_images[menu], width=65)

        with col2:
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
