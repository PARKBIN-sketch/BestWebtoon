"""
add_awards_2026_2.py — 2026 지상최대공모전 2기(올챌린저전) 수상작 20편을 data/award_lookup_input.json에 추가합니다.

쓰는 법 (프로젝트 폴더에서)
  python add_awards_2026_2.py

- 이미 들어 있는 항목은 건너뛰므로 여러 번 돌려도 중복되지 않습니다.
- 제목은 공식 발표 이미지를 보고 옮겼습니다. 글자가 작아 틀린 곳이 있을 수 있으니, 틀린 제목은 이 파일의 ITEMS에서 고친 뒤
  data/award_lookup_input.json 안의 해당 줄도 같이 고치세요. (작가 이름은 note에 적었고, 같은 이름의 다른 작품과 구분할 때 참고용입니다.)
- 추가한 뒤 GitHub Actions의 "Lookup Awards"를 실행하면 제목으로 네이버 웹툰을 찾아 data/award_lookup.json에 기록합니다.
  지금은 베스트도전에 없어서 'none'으로 나오는 것이 정상이고, 나중에 올라오면 redo=true로 다시 돌리면 잡힙니다.
"""
import json
from pathlib import Path

PATH = Path("data") / "award_lookup_input.json"
BASE = {"path": "지상최대공모전", "when": "2026", "sub": "2기 올챌린저전", "src": "메모(공식 공지형)", "conf": "A"}

ITEMS = [   # (등급, 제목, 작가 — 이미지 판독이라 틀릴 수 있음)
    ("대상", "교화", "청을"),
    ("최우수상", "헬스쿨", "우인장"),
    ("우수상", "무직도사", "이찬"),
    ("우수상", "사이비 스토리", "달수"),
    ("우수상", "애도 당하기", "고서다"),
    ("우수상", "위너테이크", "박세영"),
    ("장려상", "급식실이 물에 잠겼다.", "나눔아사과릴거야/쿠키땅"),
    ("장려상", "김조교는 연애X한다", "이설"),
    ("장려상", "시린 봄에 대하여", "정다움"),
    ("장려상", "혼자먹는소년", "반나"),
    ("입선", "고점매수", "수아"),
    ("입선", "귀하디 귀한 내 새끼", "만조"),
    ("입선", "네임드", "zoey"),
    ("입선", "발할라전", "태화로/랄바"),
    ("입선", "불사의 신부", "Govy"),
    ("입선", "뻐꾸기 낙원", "탄산딸기미/왕감자"),
    ("입선", "사흔식", "희인"),
    ("입선", "연영과 보스딸", "내일"),
    ("입선", "첫사랑 주의보", "엄후식"),
    ("입선", "함께하소서", "다자"),
]


def main():
    data = json.loads(PATH.read_text(encoding="utf-8"))
    items = data["items"]
    have = {(i["path"], i["when"], i.get("grade", ""), i["title"]) for i in items}
    added = 0
    for grade, title, author in ITEMS:
        if (BASE["path"], BASE["when"], grade, title) in have:
            continue
        items.append({**BASE, "grade": grade, "title": title, "note": f"작가(이미지 판독, 미확인): {author}"})
        added += 1
    PATH.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"추가 {added}건 / 건너뜀 {len(ITEMS) - added}건 / 전체 {len(items)}건")


if __name__ == "__main__":
    main()
