"""Codex CLI로 포트폴리오 분석 + 오늘 액션 1개 도출"""
import subprocess
import tempfile
from datetime import date
from pathlib import Path


def analyze(portfolio: list[dict], model: str = "") -> str:
    rows = "\n".join(
        f"- {r.get('티커','?')} ({r.get('역할','?')}): "
        f"{r.get('수량','?')}주 / 평단가 ${r.get('평단가($)','?')} / "
        f"현재가 ${r.get('현재가($)','?')} / 평가금액 ${r.get('평가금액($)','?')} / "
        f"비중 {r.get('비중(%)', '?')}% (목표 {r.get('목표비중(%)','?')}%) / "
        f"배당률 {r.get('배당수익률(%)','?')}%"
        for r in portfolio
    )

    prompt = f"""오늘은 {date.today()}이다.
아래는 내 포트폴리오 현황이다.

{rows}

다음 형식으로 짧게 브리핑해줘. 300자 이내.

📊 포트폴리오 요약 (전체 평가금액, 수익률 추정)
배당 현황 (평균 배당률, 월예상배당)
오늘 액션 → (비중 이탈 종목 있으면 언급, 없으면 현황 유지)

숫자는 데이터 기반으로 계산하고, 확실하지 않으면 "확인 필요"로 표시해.
코드 실행 없이 텍스트 답변만 줘."""

    with tempfile.NamedTemporaryFile(suffix=".txt", delete=False) as out_file:
        out_path = out_file.name

    cmd = ["codex", "exec", "--skip-git-repo-check", "--ephemeral", "-o", out_path]
    if model:
        cmd += ["-m", model]
    cmd.append("-")

    result = subprocess.run(cmd, input=prompt, text=True, capture_output=True)

    content = Path(out_path).read_text().strip()
    Path(out_path).unlink(missing_ok=True)

    if not content and result.returncode != 0:
        raise RuntimeError(f"Codex 실행 실패:\n{result.stderr}")

    return content
