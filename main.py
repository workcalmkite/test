<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>최혜윤의 자기소개</title>

  <style>
    body {
      margin: 0;
      font-family: "맑은 고딕", Arial, sans-serif;
      background: linear-gradient(135deg, #ffd6e8, #d9f0ff);
      color: #333;
    }

    .container {
      max-width: 800px;
      margin: 60px auto;
      background: white;
      padding: 40px;
      border-radius: 25px;
      box-shadow: 0 10px 25px rgba(0,0,0,0.15);
      text-align: center;
    }

    h1 {
      color: #ff5c8a;
      font-size: 42px;
    }

    h2 {
      color: #4a90e2;
    }

    .profile {
      font-size: 20px;
      line-height: 1.8;
    }

    .card {
      background: #f7faff;
      margin-top: 25px;
      padding: 25px;
      border-radius: 18px;
    }

    .info {
      font-size: 19px;
      line-height: 2;
      text-align: left;
      display: inline-block;
    }

    button {
      margin-top: 25px;
      padding: 12px 25px;
      border: none;
      border-radius: 30px;
      background: #ff8ab3;
      color: white;
      font-size: 17px;
      cursor: pointer;
    }

    button:hover {
      background: #ff5c8a;
    }

    #message {
      margin-top: 20px;
      font-size: 20px;
      color: #ff5c8a;
      font-weight: bold;
    }

    footer {
      margin-top: 35px;
      color: #777;
    }
  </style>
</head>

<body>
  <div class="container">
    <h1>🍦 안녕하세요!</h1>
    <h2>저는 최혜윤입니다</h2>

    <p class="profile">
      방배중학교에 다니고 있는 2013년생 학생입니다.<br>
      저의 자기소개 페이지에 오신 것을 환영합니다!
    </p>

    <div class="card">
      <h2>나의 정보</h2>
      <div class="info">
        <p>👧 이름: 최혜윤</p>
        <p>🏫 학교: 방배중학교</p>
        <p>🎂 출생: 2013년생</p>
        <p>🍨 좋아하는 음식: 아이스크림</p>
      </div>
    </div>

    <div class="card">
      <h2>자기소개</h2>
      <p>
        저는 밝고 즐겁게 생활하는 것을 좋아합니다.<br>
        특히 달콤하고 시원한 아이스크림을 좋아해요.<br>
        앞으로도 새로운 것을 많이 배우고 성장하고 싶습니다.
      </p>
    </div>

    <button onclick="showMessage()">눌러보세요!</button>
    <div id="message"></div>

    <footer>
      © 2026 최혜윤의 자기소개 페이지
    </footer>
  </div>

  <script>
    function showMessage() {
      document.getElementById("message").innerHTML =
        "방문해 주셔서 감사합니다 😊";
    }
  </script>
</body>
</html>
