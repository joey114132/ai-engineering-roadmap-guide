# 코딩 도우미 (A Coding Assistant)

> 과제 폴더의 복사본만 고치고 정해진 테스트 명령 하나만 돌리며 테스트가 통과하면 멈추는 수정 루프를 만듭니다.

**유형:** 만들기   **선수 지식:** 18/02 지식 도우미   **시간:** 약 15분

![코딩 도우미 (A Coding Assistant) 표지 그림](../assets/cover.jpg)

*AI로 만든 그림 (Z-Image Turbo)*

## 쉽게 말하면

코딩 도우미는 고장 난 프로그램 하나와 함께 작은 방에 가둔 조수예요. 프로그램은 고칠 수 있지만 할 수 있는 일은 테스트 버튼을 누르는 것뿐이에요. 불이 초록색이 되면 멈추고 아니면 최대 세 번까지 다시 해요. 집의 다른 곳으로 가는 문은 열 수 없고 다른 버튼을 고를 수도 없어요.

## 핵심 용어

- **Tool**: 파일 읽기나 쓰기처럼 앱이 모델에게 호출하도록 허락한 함수입니다.
- **Sandbox**: 모델이 만질 수 있는 폴더 복사본이고 그 밖의 경로는 모두 거절합니다.
- **Test command**: 앱이 정한 코드 검사용 명령 하나입니다.
- **Timeout**: 실행 중인 명령을 멈추게 하는 시간 제한입니다.
- **pass@k**: k번 안에 해결한 과제의 비율입니다.

## 문제

작은 함수 여섯 개에 각각 버그가 하나 있고 테스트가 하나씩 있어요. 모델이 다른 파일을 건드리거나 마음대로 실행하거나 끝없이 돌지 못하게 하면서 고치게 하려면 어떻게 해야 할까요?

## 개념

모델은 글을 제안할 뿐입니다. 어디에 쓸 수 있는지와 무엇을 실행하는지와 언제 멈추는지는 내 코드가 정합니다.

[![시도 칸이 하나씩 열리고 실패는 주황 통과는 파랑으로 바뀌는 영상](../assets/clip.gif)](../assets/clip.mp4)

*한 줄이 버그 하나이고 한 칸이 시도 한 번입니다. 한 줄은 첫 번째 통과에서 멈춥니다.*

![시도가 세 번까지인 수정 루프](../assets/diagram-fix-loop.gif)

*명령은 모델이 고르지 않습니다.*

![모든 경로를 먼저 풀어서 검사하는 흐름](../assets/diagram-path-check.gif)

*내 파일로 가는 문은 도구뿐입니다.*

![과제별 사용한 시도 횟수](../assets/fig-attempts-per-task.gif)

*세 과제는 첫 시도에 통과하고 다섯 과제는 세 번 안에 통과합니다. `median`은 끝내 통과하지 못합니다.*

<details><summary>The math (optional)</summary>

과제는 여섯 개이고 시도는 각각 세 번입니다. 통과한 시도는 add가 1번째이고 first_word가 1번째이고 vowels가 1번째이고 is_even이 2번째이고 clamp가 3번째이고 median은 없습니다.

그래서 pass@1은 6개 중 3개이며 0.50이고 pass@3은 6개 중 5개이며 0.83입니다.

가짜 모델은 정해진 패치를 되풀이하므로 이 값은 늘 같습니다. 진짜 모델에서는 실행할 때마다 달라지므로 과제마다 여러 번 돌려야 합니다.

</details>

## 만들기

모든 경로를 풀어서 폴더 밖으로 나가는 것은 거절하고 정해진 명령과 timeout으로 테스트를 돌립니다.

```python
def path(self, rel):
    p = (self.root / rel).resolve()
    if not p.is_relative_to(self.root):
        raise PermissionError(f"path leaves the task folder: {rel}")
    return p

def run_tests(root, timeout=30):
    p = subprocess.run([sys.executable, "-B", "-m", "pytest", "-x", "-q"],
                       cwd=root, capture_output=True, text=True, timeout=timeout)
    return p.returncode == 0
```

`-B` 플래그가 중요합니다. 크기가 같은 패치 둘을 1초 안에 쓰면 캐시된 `.pyc`가 재사용되어 옛 코드가 돌 수 있습니다.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/18-real-world-ai-projects/03-a-coding-assistant -q
python3 phases/18-real-world-ai-projects/03-a-coding-assistant/code/main.py
```

## 실제 도구로 보기

실제 도우미는 검색과 실행 같은 tool을 더하고 진짜 모델이 패치를 고릅니다. 세 가지 제한은 그대로 둡니다. 폴더 복사본과 정해진 테스트 명령과 시도 횟수 상한입니다.

Sources: [Claude tool use](https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview),
[Python pathlib](https://docs.python.org/3/library/pathlib.html),
[SWE-bench](https://arxiv.org/abs/2310.06770).

## 결과물

`outputs/skill-coding-assistant-check.md`는 코딩 루프가 sandbox와 정해진 명령과 timeout과 시도 횟수 상한을 갖췄는지 점검합니다.

## 연습 문제

1. 일곱 번째 버그와 테스트를 추가하고 두 번째 시도에서 고치는 패치를 만드세요.
2. 모델이 `../evil.txt`에 쓰려고 하게 만들고 루프가 살아남는지 확인하세요.
3. timeout을 1초로 낮추고 멈춰 버리는 패치를 추가하세요.
