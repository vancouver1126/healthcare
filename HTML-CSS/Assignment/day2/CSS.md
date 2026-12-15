# HTML/CSS Day 2 — CSS 기초 정리

## 1. CSS란?

CSS(Cascading Style Sheets)는 HTML 문서의 글자, 색상, 여백, 크기, 정렬 및 레이아웃 등 표현 방식을 정의하는 스타일 언어이다. HTML이 콘텐츠와 구조를 담당한다면 CSS는 그 구조가 화면에 어떻게 표시될지를 담당한다.

기본 문법:

```css
p {
    color: blue;
    font-size: 16px;
}
```

- Selector(선택자): p — 스타일을 적용할 대상
- Property(속성): color, font-size — 변경할 스타일 종류
- Value(값): blue, 16px — 속성에 적용할 값
- Declaration(선언): color: blue; — 속성과 값의 조합

Cascading은 여러 스타일 규칙이 동일한 요소에 적용될 때 출처, 중요도, 레이어, 선택자 우선순위, 선언 순서 등을 기준으로 최종 스타일을 결정하는 원리이다.

## 2. CSS 적용 방식

| 방식 | 작성 위치 | 특징 |
| --- | --- | --- |
| Inline CSS | HTML 요소의 style 속성 | 특정 요소에 직접 적용, 재사용 및 유지보수가 어려움 |
| Internal CSS | HTML head 내부의 style 태그 | 한 페이지 안에서 스타일 관리 |
| External CSS | 별도 .css 파일 | 여러 HTML에서 재사용 가능, 구조와 디자인 분리 |

### Inline CSS

```html
<p style="color: blue;">Hello CSS</p>
```

### Internal CSS

```html
<head>
    <style>
        p { color: blue; }
    </style>
</head>
```

### External CSS

```html
<head>
    <link rel="stylesheet" href="resume_style.css">
</head>
```

```css
/* resume_style.css */
p {
    color: blue;
}
```

이번 이력서는 External CSS를 사용하였다. HTML과 CSS를 분리하면 디자인 변경 시 HTML 콘텐츠를 수정하지 않아도 된다.

## 3. CSS Selector (선택자)

| 종류 | 예시 | 의미 |
| --- | --- | --- |
| 전체 선택자 | * | 모든 요소 |
| 태그 선택자 | p | 모든 p 요소 |
| 클래스 선택자 | .profile-photo | 해당 class를 가진 요소 |
| ID 선택자 | #profile | 해당 id를 가진 요소 |
| 그룹 선택자 | th, td | 두 선택자에 같은 규칙 적용 |
| 자손 선택자 | .contact-form input | 해당 클래스 내부의 모든 input |
| 자식 선택자 | ul > li | ul의 직계 자식 li |
| 속성 선택자 | input[type="email"] | type 속성이 email인 input |
| 가상 클래스 | a:hover | 마우스를 올린 링크 |

동일한 출처와 중요도 등의 조건에서는 일반적으로 ID 선택자 > 클래스 선택자 > 태그 선택자 순으로 specificity(명시도)가 높다. 같은 조건과 명시도라면 뒤에 선언한 규칙이 우선한다. Inline CSS는 일반적인 외부·내부 스타일 규칙보다 우선하지만 !important 등의 예외가 있으므로 무조건 가장 높은 것은 아니다.

## 4. Text 관련 속성

| 속성 | 역할 | 예시 |
| --- | --- | --- |
| font-size | 글자 크기 | 16px |
| font-weight | 글자 굵기 | 400, 700, bold |
| text-align | 요소 내부의 인라인 콘텐츠 수평 정렬 | left, center, right |
| font-family | 글꼴 | sans-serif |
| color | 글자 색상 | #243b50 |
| line-height | 줄 높이 | 1.7 |
| text-decoration | 밑줄 등 텍스트 장식 | none, underline |

```css
h1 {
    font-size: 36px;
    font-weight: 700;
    text-align: center;
}
```

text-align: center는 텍스트 등 인라인 콘텐츠를 가운데 정렬하는 속성이다. 블록 요소 자체의 가운데 정렬은 너비를 지정하고 margin: 0 auto 등을 사용하는 방식과 구분해야 한다.

## 5. CSS Box Model

모든 HTML 요소는 CSS 레이아웃에서 박스 형태로 표현될 수 있다. 일반적인 박스 모델은 안쪽부터 Content → Padding → Border → Margin으로 구성된다.

```text
+----------------------- Margin -----------------------+
| +--------------------- Border ---------------------+ |
| | +------------------- Padding ------------------+ | |
| | |                  Content                     | | |
| | +----------------------------------------------+ | |
| +--------------------------------------------------+ |
+------------------------------------------------------+
```

| 속성 | 역할 |
| --- | --- |
| content | 텍스트, 이미지 등의 실제 콘텐츠 영역 |
| padding | 콘텐츠와 테두리 사이의 내부 여백 |
| border | 요소의 테두리 |
| margin | 요소 외부 여백 |
| width | 너비 지정 |
| height | 높이 지정 |
| box-sizing | width와 height의 계산 방식 지정 |

### content-box와 border-box의 차이

```css
.box {
    width: 200px;
    padding: 20px;
    border: 2px solid black;
    margin: 10px;
}
```

- content-box (기본값): 테두리까지 포함한 너비 = 200 + 40 + 4 = 244px
- border-box: 테두리까지 포함한 너비 = 200px, 콘텐츠 너비 = 200 - 40 - 4 = 156px
- 좌우 margin 20px는 두 방식 모두 지정 너비 계산에 포함되지 않는다. 위 예시에서 좌우 margin을 더하면 각각 264px, 220px이다.

```css
* {
    box-sizing: border-box;
}
```

## 6. Semantic HTML과 아이템 정렬

Semantic HTML은 요소의 의미와 역할을 드러내는 태그를 사용하는 방식이다.

| 태그 | 역할 |
| --- | --- |
| header | 소개 또는 머리말 |
| main | 페이지의 주요 콘텐츠 |
| section | 주제별 콘텐츠 영역 |
| footer | 바닥글 |
| ul / ol / li | 목록 |
| table / th / td | 표의 구조 |
| form / label / input | 입력 양식 |

이번 과제에서는 header, main, section, footer를 활용해 이력서 구조를 나누었다. 이미지에는 alt를 추가하고 입력 요소에는 label을 연결했다.

```css
.resume {
    width: 90%;
    max-width: 800px;
    margin: 32px auto;
}

.intro {
    text-align: center;
}
```

margin의 좌우 auto를 사용해 너비가 지정된 블록을 가운데 정렬하고, text-align으로 소개 영역의 글자를 가운데 정렬하였다.

## 7. Responsive Design (반응형 디자인)

화면 크기에 따라 여백, 글자 크기, 이미지 크기 등이 달라지도록 설계한다.

```html
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

```css
@media (max-width: 600px) {
    .resume {
        padding: 18px;
    }

    h1 {
        font-size: 28px;
    }
}
```

Media Query는 화면 너비 등 조건에 따라 CSS를 적용한다. width의 상대값과 max-width를 함께 사용하면 넓은 화면에서 본문이 지나치게 커지는 것도 방지할 수 있다.

## 8. 실습 파일

- [resume.html](./resume.html): Semantic HTML 기반 하치와레 이력서
- [resume_style.css](./resume_style.css): 외부 CSS, Box Model, 정렬, Media Query

이번 버전은 기존 하치와레 자기소개서 내용을 기반으로 HTML/CSS 기본기를 실습하는 단계이다. Navbar와 Flexbox 중심의 확장 버전은 day3에, Grid와 Bootstrap은 JS/day1에 별도로 관리한다. 이력서의 문의 양식은 화면 구현 연습용이며 이메일 전송 서버는 연결하지 않았다.

## 참고

- [OZ Coding School 예제](https://github.com/OZ-Coding-School/AI_Healthcare_html_css_js_assignment_example/tree/main/day3_day4)
- [MDN: CSS](https://developer.mozilla.org/en-US/docs/Web/CSS)
- [MDN: CSS box model](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_box_model/Introduction_to_the_CSS_box_model)

**한 문장 요약:** HTML은 웹 페이지의 구조를 만들고 CSS는 해당 구조의 표현과 레이아웃을 정의한다.

**English practice:** CSS separates the presentation of a web page from its HTML structure.
