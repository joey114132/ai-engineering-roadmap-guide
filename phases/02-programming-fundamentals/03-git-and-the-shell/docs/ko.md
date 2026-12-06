# Git과 셸 (Git and the Shell)

> git이 역사의 어떤 변경도 알아차리는 이유를 보고 작은 셸 도구를 pipe로 잇는 법을 익힙니다.

**유형:** 만들기   **선수 지식:** 없음   **시간:** 약 15분

![Git과 셸 (Git and the Shell) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

git은 모든 쪽에 그 쪽의 내용과 바로 앞쪽의 지문을 찍어 두는 공책과 같아요. 옛날 쪽을 몰래 고치면 그 쪽의 지문이 바뀌어서 다음 쪽과 맞지 않게 되고 어긋남이 끝까지 이어져요.

셸도 같은 정신으로 작은 도구를 이어 붙여요. 한 도구가 글자를 내보내면 다음 도구가 그 글자를 읽어요.

## 핵심 용어

- **Commit**: 파일의 저장된 스냅샷에 바로 앞 commit을 가리키는 표시가 붙은 것입니다.
- **Hash**: 내용으로 계산한 고정 길이의 지문입니다. 내용이 조금만 달라도 다른 값이 나옵니다.
- **Branch**: 한 commit을 가리키며 옮길 수 있는 이름표입니다.
- **Shell**: bash처럼 명령을 입력하는 프로그램입니다.
- **Pipe**: 한 명령의 출력을 다음 명령의 입력으로 보내는 연결입니다.

## 문제

지난달에 학습시킨 모델이 오늘 것보다 결과가 좋았는데 무엇이 바뀌었는지 아무도 기억하지 못합니다. 프로젝트가 모든 버전을 남기고 아무것도 바뀌지 않았음을 어떻게 보일 수 있을까요?

## 개념

AI 작업은 코드와 데이터와 설정이 계속 바뀌므로 몰래 고쳐 쓸 수 없는 역사가 필요합니다.

[![첫 commit을 고치자 모든 commit id가 바뀌는 영상](../assets/clip.gif)](../assets/clip.mp4)

*commit 네 개는 각자 부모의 id를 품고 있습니다. 첫 메시지를 고치면 id 네 개가 모두 바뀝니다.*

![git에서 변경이 지나가는 자리](../assets/diagram-git-places.gif)

*고치고 add로 올려 두고 commit으로 봉합니다.*

![pipe로 이은 셸 도구 세 개](../assets/diagram-shell-pipe.gif)

*각 도구가 앞 도구의 글자를 읽습니다.*

![글자 하나를 고칠 때 바뀌는 해시 비트](../assets/fig-hash-bits.gif)

*글자 하나를 고치면 160비트 중 절반쯤이 뒤집힙니다.*

<details><summary>The math (optional)</summary>

파일의 id는 `blob <크기>`라는 글자와 0 바이트와 파일을 이어 붙인 것의 SHA-1입니다. `hello`와 줄바꿈이면 `ce013625030ba8dba906f756967f9e9ca394464a`이고 `git hash-object`도 같은 값을 냅니다. SHA-1은 160비트이고 좋은 해시는 글자 하나가 바뀔 때 그 절반인 80비트쯤을 뒤집습니다.

commit의 id에는 파일들과 부모의 id가 들어갑니다. 그래서 네 개 중 첫 commit을 고치면 id 4개가 모두 바뀌고 마지막만 고치면 1개만 바뀝니다.

</details>

## 만들기

commit은 파일 id와 부모 id와 메시지를 해시합니다. 같은 파일이 두 commit에 있어도 id가 같으므로 한 번만 저장됩니다.

```python
def blob_id(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
```

`Repo.commit`과 `log`와 `checkout`과 `diff`가 그 위에 올라가고 `uniq_count`는 `sort | uniq -c`가 하는 일을 합니다. 여기의 commit 글은 단순화한 것이라 파일 id만 git과 같습니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/02-programming-fundamentals/03-git-and-the-shell -q
python3 phases/02-programming-fundamentals/03-git-and-the-shell/code/main.py
```

## 실제 도구로 보기

진짜 git은 `git log`와 `git diff`와 `git checkout`으로 같은 일을 합니다. 셸에서 `grep ERROR run.log | sort | uniq -c`를 해 보세요.

Sources: [Pro Git](https://git-scm.com/book/en/v2),
[The Linux Command Line](https://linuxcommand.org/tlcl.php).

## 결과물

`outputs/skill-safe-git-workflow.md`는 commit하기 전에 변경을 점검하고 무언가를 망가뜨린 commit을 찾아 줍니다.

## 연습 문제

1. `blob_id(b"hello")`를 돌려 `printf hello | git hash-object --stdin`과 비교하세요.
2. `replay`에서 마지막 commit 메시지만 바꾸고 id가 몇 개 바뀌는지 세어 보세요.
3. 로그에서 가장 흔한 줄 세 개를 보여 주는 pipeline을 쓰세요.
