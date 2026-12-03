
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

    col1, col2, col3, col4 = st.columns([1, 2.5, 1, 1])

    with col1:
        # 메뉴 사진 표시
        st.image(menu_images[menu], width=75)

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

# 각 메뉴의 좋아요와 싫어요 차이 계산
vote_differences = {}

for menu in menus:
    like = st.session_state.votes[menu]["like"]
    dislike = st.session_state.votes[menu]["dislike"]

    vote_differences[menu] = like - dislike

# 오늘의 인기 메뉴 찾기
popular_menu = max(
    menus,
    key=lambda menu: vote_differences[menu]
)

# 오늘의 비인기 메뉴 찾기
unpopular_menu = min(
    menus,
    key=lambda menu: vote_differences[menu]
)

# 인기 메뉴 출력
st.subheader("🏆 오늘의 인기 메뉴")

if vote_differences[popular_menu] > 0:

    col1, col2 = st.columns([1, 4])

    with col1:
        st.image(menu_images[popular_menu], width=75)

    with col2:
        st.write(f"❤️ **{popular_menu}**")
        st.caption(
            f"좋아요 {st.session_state.votes[popular_menu]['like']}표 / "
            f"싫어요 {st.session_state.votes[popular_menu]['dislike']}표"
        )

else:
    st.write("아직 인기 메뉴가 없어요!")

st.divider()

# 비인기 메뉴 출력
st.subheader("💔 오늘의 비인기 메뉴")

if vote_differences[unpopular_menu] < 0:

    col1, col2 = st.columns([1, 4])

    with col1:
        st.image(menu_images[unpopular_menu], width=75)

    with col2:
        st.write(f"💔 **{unpopular_menu}**")
        st.caption(
            f"좋아요 {st.session_state.votes[unpopular_menu]['like']}표 / "
            f"싫어요 {st.session_state.votes[unpopular_menu]['dislike']}표"
        )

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


# 빈티지 레스토랑 디자인 CSS
st.markdown("""
<style>

/* 전체 배경 */
.stApp {
    background-color: #241715;
    color: #f5e6ca;
    font-family: Georgia, serif;
}

/* 메인 콘텐츠 */
.block-container {
    max-width: 850px;
    padding-top: 3rem;
    padding-bottom: 3rem;
}

/* 제목 */
h1 {
    color: #f3d9a4 !important;
    text-align: center;
    font-family: Georgia, serif;
    letter-spacing: 3px;
    border-bottom: 3px double #b58a55;
    padding-bottom: 20px;
}

h2, h3 {
    color: #e7c18a !important;
    font-family: Georgia, serif;
}

/* 일반 글씨 */
p, label {
    color: #f5e6ca !important;
}

/* 버튼 */
.stButton > button {
    background-color: #702d2b;
    color: #fff0d5;
    border: 1px solid #c49a62;
    border-radius: 5px;
    font-family: Georgia, serif;
    font-weight: bold;
    transition: 0.2s;
}

/* 버튼에 마우스를 올렸을 때 */
.stButton > button:hover {
    background-color: #a3483c;
    color: white;
    border: 1px solid #f3d9a4;
}

/* 구분선 */
hr {
    border-color: #9b754b;
}

/* 이미지 모서리 */
.stImage img {
    border: 2px solid #b58a55;
    border-radius: 5px;
}

/* 안내 문구 */
.stCaption {
    color: #cdbb9e !important;
}

</style>
""", unsafe_allow_html=True)
