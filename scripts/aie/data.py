# 코스 데이터: phases/*/* 폴더 읽기, 레슨 id 해석, 언어별 문서·퀴즈·fun.json
import json
import os
import re
from functools import cached_property
from pathlib import Path

DEFAULT_ROOT = Path(__file__).resolve().parents[2]
PHASE_KO = {"mathematics-and-foundations": "수학과 기초", "programming-fundamentals": "프로그래밍 기초", "python-for-ai": "AI를 위한 파이썬",
            "data-engineering": "데이터 엔지니어링", "machine-learning": "머신러닝", "deep-learning": "딥러닝", "natural-language-processing": "자연어 처리",
            "large-language-models": "대규모 언어 모델", "generative-ai": "생성형 AI", "rag-systems": "RAG 시스템", "ai-agents": "AI 에이전트",
            "ai-frameworks-and-libraries": "AI 프레임워크와 라이브러리", "vector-databases-and-storage": "벡터 데이터베이스와 저장소",
            "ai-backend-and-api-development": "AI 백엔드와 API 개발", "mlops-and-llmops": "MLOps와 LLMOps", "ai-infrastructure-and-deployment": "AI 인프라와 배포",
            "ai-security-and-governance": "AI 보안과 거버넌스", "real-world-ai-projects": "실전 AI 프로젝트"}
ACRONYMS = {"ai": "AI", "rag": "RAG", "api": "API", "mlops": "MLOps", "llmops": "LLMOps", "sql": "SQL", "gpt": "GPT", "gpus": "GPUs", "kv": "KV"}
SMALL = {"and", "of", "to", "in", "for", "vs", "with", "the", "a"}


def nice(slug):
    out = []
    for i, w in enumerate(slug.split("-")):
        if w in ACRONYMS:
            out.append(ACRONYMS[w])
        elif i and w in SMALL:
            out.append(w)
        else:
            out.append(w.capitalize())
    return " ".join(out)


def default_lang():
    for k in ("LC_ALL", "LC_MESSAGES", "LANG"):
        v = os.environ.get(k)
        if v:
            return "ko" if v.lower().startswith("ko") else "en"
    return "en"


def _heading(path):
    try:
        m = re.search(r"^# (.+)$", path.read_text(encoding="utf-8"), re.M)
    except OSError:
        return None
    return m.group(1).strip() if m else None


class Phase:
    def __init__(self, path):
        self.path, self.no, self.slug = path, path.name[:2], path.name[3:]
        self.lessons = []

    def title(self, lang="en"):
        return PHASE_KO.get(self.slug, nice(self.slug)) if lang == "ko" else nice(self.slug)


class Lesson:
    def __init__(self, path, phase):
        self.path, self.phase = path, phase
        self.num, self.slug = path.name[:2], path.name[3:]
        self.id = f"{phase.no}-{path.name}"          # 웹사이트와 같은 id: 07-02-attention
        self.short = f"{phase.no}-{self.num}"

    def title(self, lang="en"):
        return (_heading(self.doc_path(lang)) if lang == "ko" else None) or _heading(self.path / "docs" / "en.md") or nice(self.slug)

    def doc_path(self, lang="en"):
        p = self.path / "docs" / f"{lang}.md"
        return p if p.exists() else self.path / "docs" / "en.md"

    def _json(self, name):
        try:
            return json.loads((self.path / name).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None

    def quiz(self, lang="en"):
        return (self._json("quiz.ko.json") if lang == "ko" else None) or self._json("quiz.json") or []

    def fun(self, lang="en"):
        f = self._json("fun.json") or {}
        return dict(f.get(lang) or f.get("en") or {})

    def assets(self):
        return sorted((self.path / "assets").glob("*.png"))


class Course:
    def __init__(self, root):
        self.root = Path(root)
        self.phases = []
        for pd in sorted((self.root / "phases").glob("[0-9][0-9]-*")):
            ph = Phase(pd)
            ph.lessons = [Lesson(ld, ph) for ld in sorted(pd.glob("[0-9][0-9]-*")) if ld.is_dir()]
            if ph.lessons:
                self.phases.append(ph)
        self.lessons = [l for p in self.phases for l in p.lessons]

    @cached_property
    def phase_ids(self):
        return {p.no: [l.id for l in p.lessons] for p in self.phases}

    def by_id(self, lesson_id):
        return next((l for l in self.lessons if l.id == lesson_id), None)

    def resolve(self, query):
        q = query.strip().lower()
        m = re.fullmatch(r"(\d{1,2})-(\d{1,2})", q)
        if m:
            short = f"{int(m[1]):02d}-{int(m[2]):02d}"
            hit = [l for l in self.lessons if l.short == short]
        else:
            hit = [l for l in self.lessons if l.id == q] or [l for l in self.lessons if q in l.id]
        if len(hit) == 1:
            return hit[0]
        if not hit:
            raise LookupError(f"nothing matches '{query}'")
        names = ", ".join(l.id for l in hit[:5]) + (" ..." if len(hit) > 5 else "")
        raise LookupError(f"'{query}' matches {len(hit)} lessons: {names}")

    def next_lesson(self, state, done_fn):
        return next((l for l in self.lessons if not done_fn(state, l.id)), None)


def load_course(root=None):
    root = Path(root or os.environ.get("AIE_ROOT") or DEFAULT_ROOT)
    if not (root / "phases").is_dir():
        raise SystemExit(f"no course found: {root} has no phases/ folder (check AIE_ROOT)")
    return Course(root)
