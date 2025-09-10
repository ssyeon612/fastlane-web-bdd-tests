Feature: 로그인 기능

  Scenario Outline: 유효한 자격으로 로그인하면 마이페이지 진입에 성공한다
    Given 메인 페이지에 접속한다
    When 마이페이지로 이동한다
    And "로그인 / 회원가입하기" 버튼을 클릭한다
    And "아이디 또는 다른 방법으로 로그인"을 선택한다
    And "아이디로 로그인" 방식을 선택한다
    And 아이디 "<user_id>"와 비밀번호 "<user_pw>"로 로그인한다
    Then 마이페이지가 보여야 한다

    Examples:
      | user_id     | user_pw     |
      | sytest04    | qwer1234!   |